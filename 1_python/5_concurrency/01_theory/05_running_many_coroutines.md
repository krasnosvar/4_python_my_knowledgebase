# Конкурентный запуск многих корутин: gather, as_completed и TaskGroup

В предыдущих уроках мы создавали конкурентные задачи вручную через
`task = asyncio.create_task(...)`, а затем поочерёдно дожидались их через
`await task`. Однако если требуется запустить десятки или сотни запросов
одновременно, ручное создание и ожидание каждого `Task` становится
громоздким.

Для группового управления корутинами стандартная библиотека предоставляет
три основных инструмента: `asyncio.gather`, `asyncio.as_completed` и
современный контекстный менеджер `asyncio.TaskGroup`.

## asyncio.gather: запуск пачки корутин с сохранением порядка

Функция `asyncio.gather(*aws, return_exceptions=False)` принимает произвольное
число awaitable-объектов и возвращает список их результатов:

```python
import asyncio

async def fetch_api(service: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"Ответ от {service}"

async def main() -> None:
    # Запускаем три запроса параллельно:
    results = await asyncio.gather(
        fetch_api("Сервис-1", 0.3),
        fetch_api("Сервис-2", 0.1),
        fetch_api("Сервис-3", 0.2),
    )
    print(results)
    # ['Ответ от Сервис-1', 'Ответ от Сервис-2', 'Ответ от Сервис-3']

asyncio.run(main())
```

Ключевые свойства `gather`:
- **Порядок результатов строго сохранён**: список результатов всегда
  соответствует порядку переданных позиционных аргументов, независимо от
  того, какая из задач завершилась раньше (в примере «Сервис-2» выполнился
  быстрее всех, но его результат остался вторым элементом списка).
- **Поведение при ошибке по умолчанию (`return_exceptions=False`)**:
  если одна из задач падает с исключением, `gather` немедленно прерывает
  ожидание и пробрасывает это исключение вызывающему коду.
  **Но внимание**: остальные задачи в этот момент **не отменяются**! Они
  продолжают тихо работать в фоне как задачи-«зомби», тратя сетевые сокеты
  и память. Это частый источник скрытых утечек ресурсов.
- **Режим обработки ошибок (`return_exceptions=True`)**:
  исключения не выбрасываются, а возвращаются как обычные объекты
  внутри результирующего списка:

```python
results = await asyncio.gather(*tasks, return_exceptions=True)
for item in results:
    if isinstance(item, Exception):
        print(f"Ошибка запроса: {item}")
    else:
        print(f"Успешный ответ: {item}")
```

## asyncio.as_completed: обработка результатов по мере готовности

Если порядок аргументов не важен, а результаты нужно обрабатывать
максимально быстро по мере их поступления (например, для прогресс-бара
или отдачи клиенту первого ответившего сервера), используют
генератор `asyncio.as_completed(aws)`:

```python
import asyncio

async def fetch_server(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"Данные с {name}"

async def main() -> None:
    tasks = [
        fetch_server("Server-A", 0.5),
        fetch_server("Server-B", 0.1),
        fetch_server("Server-C", 0.3),
    ]

    for future in asyncio.as_completed(tasks):
        result = await future
        print(f"Получен результат: {result}")
        # Первым напечатается Server-B (0.1 c), затем Server-C, потом Server-A

asyncio.run(main())
```

При падении одной из задач исключение всплывёт именно в момент вызова
`await future` для соответствующего упавшего элемента.

## Структурная конкурентность: asyncio.TaskGroup (Python 3.11+)

Концепция **структурной конкурентности** (structured concurrency) требует,
чтобы время жизни группы конкурентных задач было чётко ограничено блоком
кода: задачи не должны «убегать» в фон и продолжать выполняться после
выхода из блока или при аварийном завершении соседа.

Для этого в Python 3.11 появился контекстный менеджер `asyncio.TaskGroup`:

```python
import asyncio

async def fetch_data(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"Результат {name}"

async def main() -> None:
    results: list[str] = []

    async with asyncio.TaskGroup() as tg:
        # tg.create_task регистрирует задачу внутри группы:
        task1 = tg.create_task(fetch_data("Task-1", 0.2))
        task2 = tg.create_task(fetch_data("Task-2", 0.1))

    # Выход из контекстного менеджера возможен ТОЛЬКО после того,
    # как ВСЕ задачи группы завершились:
    print(task1.result())
    print(task2.result())

asyncio.run(main())
```

### Гарантированная отмена и ExceptionGroup (PEP 654)

Главное преимущество `TaskGroup` над `gather`:
1. Если хотя бы одна задача в группе выбрасывает исключение, `TaskGroup`
   **автоматически отменяет все остальные задачи группы** через вызов
   `cancel()`. Никаких брошенных фоновых процессов не остаётся.
2. Если несколько задач упали одновременно или выбросили ошибки во время
   отмены, все исключения упаковываются в специальный контейнер -
   `ExceptionGroup`.
3. Для точечного перехвата исключений из группы используется новый
   синтаксис Python 3.11 `except*`:

```python
import asyncio

async def long_task(name: str) -> None:
    try:
        await asyncio.sleep(5.0)
    except asyncio.CancelledError:
        print(f"Задача {name} была корректно отменена!")
        raise

async def failing_task() -> None:
    await asyncio.sleep(0.05)
    raise ValueError("Сбой проверки параметров!")

async def main() -> None:
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(long_task("Воркер-1"))
            tg.create_task(failing_task())
    except* ValueError as eg:
        print(f"Поймана группа ошибок ValueError: {len(eg.exceptions)} шт.")
        for exc in eg.exceptions:
            print(f"  Детали ошибки: {exc}")

asyncio.run(main())
```

В блоке `except* ValueError as eg:` переменная `eg.exceptions` содержит
список всех перехваченных исключений данного типа.

Этот механизм напрямую подготавливает вас к выполнению упражнения
`06_taskgroup_error_handling`.

## Сравнительная таблица инструментов

| Инструмент | Порядок результатов | Поведение при ошибке | Версия |
|---|---|---|---|
| `gather()` | Как в аргументах | Первая ошибка наружу, остальные в фоне | Все |
| `gather(return...)` | Как в аргументах | Ошибки как значения | Все |
| `as_completed()` | По готовности | Ошибка на конкретном `await` | Все |
| `TaskGroup` | Ручной сбор | Отменяет остальных, `ExceptionGroup` | 3.11+ |

В современном коде на Python 3.11+ при запуске взаимосвязанных операций
рекомендуется предпочитать `TaskGroup`.

---

## Проверить понимание

1. В чём главная опасность использования `await asyncio.gather(t1, t2)`
   по умолчанию при сбое задачи `t1`?
2. Чем синтаксис `except* KeyError as eg:` отличается от обычного
   `except KeyError:` при работе с `TaskGroup`?

<details>
<summary>Разбор</summary>

1. По умолчанию `gather` пробросит ошибку из `t1`, но не отменит задачу `t2`.
   Задача `t2` продолжит тихо выполняться в фоне цикла событий, удерживая
   сокеты, дескрипторы файлов или выполняя ненужные мутации в базе данных.
2. Конструкция `except*` предназначена для распаковки `ExceptionGroup`.
   Она перехватывает все исключения указанного типа из группы, позволяя
   обойти `eg.exceptions`, при этом остальные несвязанные типы исключений
   могут быть перехвачены соседними блоками `except*`. Обычный `except`
   поймал бы только саму обёртку `ExceptionGroup`, но не внутренние ошибки.

</details>

Дальше: пулы потоков и процессов concurrent.futures и мост в
[следующем уроке](./06_concurrent_futures_and_executors.md).

# Примитивы синхронизации в asyncio и threading

В `asyncio` есть собственное семейство примитивов синхронизации:
`asyncio.Lock`, `asyncio.Semaphore`, `asyncio.Event`, `asyncio.Condition`
и `asyncio.Queue`.

Они **не взаимозаменяемы** с примитивами из модуля `threading`:
- Примитивы `asyncio` не являются потокобезопасными и предназначены только
  для координации корутин внутри одного цикла событий.
- Использование `threading.Lock` или `queue.Queue` внутри корутины
  недопустимо: метод `lock.acquire()` заблокирует системный поток ОС и
  заморозит весь event loop вместе со всеми остальными задачами.

## Зачем блокировки в однопоточном asyncio: гонка check-then-act

Казалось бы, если цикл событий работает в одном системном потоке, то
гонки данных невозможны. Это верно для непрерывных синхронных участков кода.
Однако если между проверкой условия и изменением состояния программы
присутствует вызов `await`, возникает классическая гонка типа
**check-then-act** (проверил, подождал, изменил).

Рассмотрим банковский счёт:

```python
import asyncio

balance = 100

async def unsafe_withdraw(amount: int) -> None:
    global balance
    # Шаг 1: Проверка (check)
    if balance >= amount:
        # Шаг 2: Пауза на I/O (запрос к базе данных или стороннему API)
        await asyncio.sleep(0.01)
        # Шаг 3: Списание (act)
        balance -= amount
        print(f"Списано {amount}, остаток: {balance}")
    else:
        print(f"Отказано: недостаточно средств для списания {amount}")

async def main() -> None:
    # Запускаем два списания по 80 рублей при балансе 100 рублей:
    await asyncio.gather(unsafe_withdraw(80), unsafe_withdraw(80))
    print(f"Итоговый баланс: {balance}")

asyncio.run(main())
```

Обе задачи одновременно увидят баланс 100, пройдут условие `if`,
приостановятся в точке `await` и после возобновления обе спишут по 80.
Баланс уйдёт в недопустимый минус (`-60`).

## asyncio.Lock: защита критической секции

Примитив `asyncio.Lock` гарантирует, что участок кода между входом и выходом
из блокировки исполняет только одна корутина:

```python
import asyncio

balance = 100
lock = asyncio.Lock()

async def safe_withdraw(amount: int) -> None:
    global balance
    async with lock:
        if balance >= amount:
            await asyncio.sleep(0.01)  # I/O под защитой блокировки
            balance -= amount
            print(f"Списано {amount}, остаток: {balance}")
        else:
            print(f"Отказано в списании {amount}")

async def main() -> None:
    await asyncio.gather(safe_withdraw(80), safe_withdraw(80))
    print(f"Итоговый баланс: {balance}")  # Ровно 20 рублей

asyncio.run(main())
```

Контекстный менеджер `async with lock:` асинхронно ждёт освобождения замка,
не блокируя поток ОС. Если замок занят, задача приостанавливается, а loop
выполняет другие полезные действия.

`asyncio.Lock` не является реентрантным (не re-entrant): повторный вызов
`acquire()` из той же задачи приведёт к вечной взаимоблокировке (deadlock).

## asyncio.Semaphore: ограничение параллелизма

В отличие от `Lock`, который разрешает доступ только одной задаче,
`asyncio.Semaphore` хранит счётчик свободных слотов и разрешает одновременный
доступ `N` задачам.

Это основной инструмент для предотвращения перегрузки серверов (rate limit
по одновременным подключениям) и исчерпания файловых дескрипторов.

### Пример: ограничение одновременных загрузок

```python
import asyncio

async def download_file(
    file_id: int,
    sem: asyncio.Semaphore,
    stats: dict[str, int]
) -> str:
    # Ожидаем свободный слот в семафоре:
    async with sem:
        stats["active"] += 1
        stats["max_active"] = max(stats["max_active"], stats["active"])
        # Имитируем скачивание по сети:
        await asyncio.sleep(0.05)
        stats["active"] -= 1
        return f"file-{file_id}-done"

async def main() -> None:
    # Ограничиваем не более 3 одновременных скачиваний:
    sem = asyncio.Semaphore(3)
    stats = {"active": 0, "max_active": 0}

    tasks = [download_file(i, sem, stats) for i in range(10)]
    results = await asyncio.gather(*tasks)

    print(f"Успешно скачано: {len(results)}")
    print(f"Максимум параллельных задач: {stats['max_active']}")  # Ровно 3

asyncio.run(main())
```

Этот паттерн напрямую готовит вас к упражнению
`04_semaphore_limited_downloads`.

## asyncio.Event и asyncio.Condition: сигналы готовности

`asyncio.Event` - флаг состояния («сигнал дан» / «сигнал не дан»):
- `event.set()` - переводит флаг в состояние True и мгновенно будит все
  корутины, ожидающие на `await event.wait()`;
- `event.clear()` - сбрасывает флаг обратно в False;
- `event.is_set()` - проверяет текущее состояние.

```python
import asyncio

ready = asyncio.Event()

async def worker(worker_id: int) -> None:
    print(f"Воркер {worker_id} ожидает сигнала...")
    await ready.wait()
    print(f"Воркер {worker_id} начал обработку!")

async def initializer() -> None:
    print("Инициализация сервиса (загрузка конфигов, кэша)...")
    await asyncio.sleep(0.2)
    print("Сервис готов, подаём сигнал всем воркерам!")
    ready.set()

async def main() -> None:
    await asyncio.gather(worker(1), worker(2), initializer())

asyncio.run(main())
```

`asyncio.Condition` объединяет блокировку с возможностью ожидать произвольного
логического условия через `await cond.wait()`, пробуждая отдельные задачи
через `cond.notify(n)` или всех через `cond.notify_all()`. В реальных
бэкенд-задачах вместо `Condition` обычно удобнее использовать очередь
`asyncio.Queue`.

## asyncio.Queue: конвейер Producer / Consumer

`asyncio.Queue` - потокобезопасная в рамках event loop асинхронная очередь
первым пришёл - первым ушёл (FIFO).

Ключевые свойства:
- **Механизм backpressure через `maxsize`**: если очередь заполнена
  (`queue.qsize() == maxsize`), метод `await queue.put(item)` приостанавливает
  производителя (producer) до тех пор, пока потребители (consumers) не
  освободят место. Это защищает приложение от переполнения оперативной
  памяти, если продюсер генерирует сообщения быстрее, чем воркеры успевают
  их сохранять.
- **Два способа корректной остановки воркеров**:
  1. **Сигнал завершения (sentinel / маркер `None`)**: продюсер после
     отправки всех полезных данных отправляет в очередь специальное
     значение (обычно `None`) ровно столько раз, сколько запущено воркеров.
     Воркер, прочитав `None`, завершает свой цикл обработки и выходит.
     Именно этот подход используется в упражнении
     `05_producer_consumer_queue`.
  2. **Связка `task_done()` + `await queue.join()`**: воркер после обработки
     каждого элемента вызывает `queue.task_done()`. Продюсер вызывает
     `await queue.join()`, дожидаясь момента, когда счётчик необработанных
     задач упадёт до нуля.

Пример конвейера с sentinel-маркером:

```python
import asyncio

async def producer(
    queue: asyncio.Queue[int | None],
    n_items: int,
    n_consumers: int
) -> None:
    for item in range(n_items):
        await queue.put(item)
    # Отправляем sentinel по одному на каждого потребителя:
    for _ in range(n_consumers):
        await queue.put(None)

async def consumer(
    queue: asyncio.Queue[int | None],
    results: list[int]
) -> None:
    while True:
        item = await queue.get()
        if item is None:
            queue.task_done()
            break
        results.append(item * item)
        queue.task_done()
```

## Сравнительная таблица примитивов

| `asyncio` | `threading` | Назначение |
|---|---|---|
| `Lock` | `Lock` | Взаимное исключение критической секции |
| `Semaphore` | `Semaphore` | Ограничение одновременного доступа |
| `Event` | `Event` | Широковещательный сигнал через `set()` |
| `Condition` | `Condition` | Ожидание произвольного логического условия |
| `Queue` | `queue.Queue` | Очередь задач (асинхронные `get`/`put`) |

Помните: класс `queue.Queue` предназначен для потоков ОС из модуля
`threading`. Использовать его внутри корутин `asyncio` нельзя: вызовы `get()`
и `put()` без `await` заблокируют весь поток CPython.

---

## Проверить понимание

1. Зачем защищать проверку `if balance >= amount:` примитивом `asyncio.Lock`,
   если Python-интерпретатор работает в один системный поток?
2. Почему в конвейере Producer/Consumer с тремя потребителями продюсер
   должен отправить именно три маркера `None`, а не один?

<details>
<summary>Разбор</summary>

1. Хотя поток один, внутри корутины после проверки условия может стоять
   вызов `await` (например, обращение к базе данных или внешнему API). В этот
   момент цикл событий переключается на другие задачи. Если вторая корутина
   вызовет ту же функцию, она прочитает старое состояние баланса до того,
   как первая корутина успеет списать средства. `asyncio.Lock` предотвращает
   вход других корутин в критическую секцию.
2. Маркер `None` извлекается из очереди ровно один раз конкретным
   воркером. Первый воркер получит маркер и завершит работу. Если маркер был
   всего один, остальные два воркера останутся навсегда заблокированными на
   вызове `await queue.get()`, ожидая новых элементов. Поэтому продюсер обязан
   отправить по одному маркеру для каждого запущенного потребителя.

</details>

Дальше: конкурентный запуск множества корутин в
[следующем уроке](./05_running_many_coroutines.md).

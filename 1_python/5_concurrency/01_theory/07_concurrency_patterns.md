# Практические паттерны конкурентного ввода-вывода

В реальных бэкенд-сервисах конкурентный код сталкивается с типовыми
инженерными задачами: соблюдением лимитов сторонних API, безопасным
выполнением фоновых операций, корректным завершением работы сервиса
(Graceful Shutdown), а также работой с файлами и сетью под защитой
таймаутов.

## Ограничение параллелизма против ограничения частоты запросов

Важно чётко различать два принципиально разных вида ограничений:

1. **Ограничение параллелизма (Concurrency Limiting)**: «одновременно
   выполняется не более N операций». Для этого используется
   `asyncio.Semaphore(N)`. Семафор защищает локальные ресурсы приложения:
   размер пула соединений с БД или количество открытых сокетов операционной
   системы.
2. **Ограничение частоты во времени (Rate Limiting)**: «не более R
   запросов в секунду». Семафор здесь не поможет: если 100 запросов
   выполняются мгновенно, семафор пропустит их за долю секунды и вызовет
   блокировку со стороны внешнего сервиса (HTTP 429 Too Many Requests).
   Для соблюдения частоты нужен Rate Limiter.

### Алгоритм RateLimiter на основе интервалов времени

Для ограничения частоты запросов вычисляют минимальный интервал между
соседними операциями: `self._interval = 1.0 / rate` (например, при лимите
4 запроса в секунду интервал равен `0.25` с).

Реализация алгоритма:

```python
import asyncio
import time

class RateLimiter:
    """Ограничивает частоту до rate вызовов в секунду."""

    def __init__(self, rate: float) -> None:
        self._interval = 1.0 / rate
        self._lock = asyncio.Lock()
        self._next_allowed = 0.0

    async def acquire(self) -> None:
        async with self._lock:
            now = time.monotonic()
            wait_time = self._next_allowed - now
            if wait_time > 0:
                await asyncio.sleep(wait_time)
                now = time.monotonic()
            # Сдвигаем метку следующего разрешённого запроса:
            self._next_allowed = max(now, self._next_allowed) + self._interval
```

Разбор логики:
- Для точного измерения временных интервалов обязательно используется
  функция `time.monotonic()`, так как системные часы `time.time()` могут
  совершать скачки из-за синхронизации NTP.
- Блокировка `self._lock` защищает расчёт времени от гонки между корутинами.
- Переменная `self._next_allowed` фиксирует момент времени, когда может быть
  выполнен следующий запрос. Если текущее время меньше `self._next_allowed`,
  задача делает паузу на `await asyncio.sleep(wait_time)`.

Этот паттерн напрямую готовит вас к упражнению
`08_rate_limited_api_client`.

## Фоновые задачи (fire-and-forget) и логирование ошибок

В веб-приложениях (например, в обработчиках FastAPI) часто требуется
запустить операцию в фоне без ожидания клиентом: отправить письмо,
поставить аналитику или прогреть кэш.

Типичная ошибка:

```python
asyncio.create_task(send_email())  # Опасно: ссылка потеряна!
```

Если не сохранить сильную ссылку на объект `Task`, сборщик мусора CPython
может уничтожить задачу до её завершения. Кроме того, если фоновая задача
упадёт с ошибкой, исключение будет молча проглочено, а в терминале
появится лишь запоздалое предупреждение `Task exception was never retrieved`.

### Паттерн безопасного реестра фоновых задач

```python
import asyncio
import logging

# Глобальный реестр сильных ссылок на активные фоновые задачи:
background_tasks: set[asyncio.Task] = set()

def handle_task_result(task: asyncio.Task) -> None:
    # Удаляем задачу из реестра по завершении:
    background_tasks.discard(task)
    # Если задача упала с ошибкой, логируем её:
    if not task.cancelled() and task.exception() is not None:
        logging.error(
            "Фоновая задача завершилась с ошибкой: %s",
            task.exception(),
            exc_info=task.exception()
        )

def spawn_background_task(coro) -> asyncio.Task:
    task = asyncio.create_task(coro)
    background_tasks.add(task)
    task.add_done_callback(handle_task_result)
    return task
```

Для записи ошибок используется стандартный модуль логирования `logging`,
подробно разобранный в
[модуле logging](../../6_standard_library/01_theory/07_logging_basics.md).
Метод `task.add_done_callback` гарантирует, что завершившаяся задача
будет автоматически удалена из множества `background_tasks`, не создавая
утечек памяти.

## Graceful Shutdown: корректная остановка сервиса

При перезапуске контейнера или остановке веб-сервера по сигналу ОС
(`SIGINT` / `SIGTERM`) необходимо корректно дождаться завершения всех
активных фоновых задач, не обрывая их грубо посередине записи данных:

```python
import asyncio

async def graceful_shutdown(tasks: set[asyncio.Task], timeout: float = 5.0):
    print(f"Останавливаем {len(tasks)} фоновых задач...")
    for t in tasks:
        t.cancel()

    # Ждём завершения отменённых задач:
    results = await asyncio.gather(*tasks, return_exceptions=True)
    print("Все фоновые задачи успешно остановлены.")
```

Параметр `return_exceptions=True` здесь критически важен: при отмене задачи
выбрасывают `asyncio.CancelledError`. Без флага `return_exceptions=True`
функция `gather` упала бы на первом же исключении отмены, не дождавшись
остальных воркеров.

## Конкурентная работа с файлами и сетью

### Чтение и запись файлов без блокировки event loop

Стандартные функции `open()`, `file.read()` и `file.write()` в Python
являются синхронными системными вызовами ОС. Внутри цикла событий их
выносят в пул системных потоков:

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

def read_file_sync(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

async def read_files_concurrently(paths: list[str]) -> list[str]:
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=8) as pool:
        tasks = [
            loop.run_in_executor(pool, read_file_sync, path)
            for path in paths
        ]
        return await asyncio.gather(*tasks)
```

### Сетевые вызовы с семафором и таймаутом (asyncio.timeout)

Любая операция ввода-вывода в распределённых системах обязана ограничивать
время ожидания. Начиная с Python 3.11 для этого предназначен контекстный
менеджер `asyncio.timeout()`:

```python
import asyncio

async def safe_network_fetch(url: str, sem: asyncio.Semaphore) -> str:
    async with sem:
        try:
            # Устанавливаем жёсткий лимит ожидания в 2.5 секунды:
            async with asyncio.timeout(2.5):
                # Имитируем асинхронный сетевой запрос:
                await asyncio.sleep(0.5)
                return f"Данные с {url}"
        except TimeoutError:
            print(f"Превышено время ожидания ответа от {url}!")
            return "fallback_data"
```

Контекстный менеджер `asyncio.timeout()` гарантирует отмену всей цепочки
вложенных асинхронных операций, если сервис не уложился в заданный интервал.

## Итоговый инженерный чеклист по конкурентности

1. **CPU-bound или I/O-bound?**
   - Вычисления -> `multiprocessing` или C-расширения (`numpy`).
   - Ожидание сети/БД -> `asyncio` или `ThreadPoolExecutor`.
2. **Никогда не блокируйте Event Loop**:
   - Никаких `time.sleep()`, синхронного `requests.get()` или `open().read()`
     напрямую внутри корутин. Выносите их через `asyncio.to_thread()`.
3. **Всегда ограничивайте параллелизм**:
   - Не запускайте «сырой» `asyncio.gather(*[100_000 запросов])`. Всегда
     используйте `asyncio.Semaphore` или фиксированный пул воркеров.
4. **Храните сильные ссылки на Task**:
   - Защищайте задачи от сборщика мусора через множества активных ссылок
     и очищайте их в `add_done_callback()`.
5. **Всегда ставьте таймауты на сетевой ввод-вывод**:
   - Оборачивайте внешние запросы в `async with asyncio.timeout(...)`.

---

## Проверить понимание

1. Почему при остановке группы фоновых задач через
   `await asyncio.gather(*tasks, return_exceptions=True)` обязателен
   параметр `return_exceptions=True`?
2. В чём разница между `asyncio.Semaphore(5)` и `RateLimiter(rate=5)`?

<details>
<summary>Разбор</summary>

1. Когда фоновым задачам посылается сигнал отмены через `t.cancel()`, внутри
   них возникает исключение `asyncio.CancelledError`. Без параметра
   `return_exceptions=True` функция `gather` немедленно выбросит наружу первое
   же пойманное исключение отмены и прервёт собственное ожидание, оставив
   остальные задачи незавершёнными.
2. `asyncio.Semaphore(5)` ограничивает число одновременно активных задач (не
   более 5 параллельных запросов в один момент времени).
   `RateLimiter(rate=5)` ограничивает частоту запросов во времени (не более
   5 запросов за секунду). Если 5 задач завершатся за 1 миллисекунду, семафор
   сразу разрешит запустить следующие 5 задач, а RateLimiter заставит их
   ждать следующего временного интервала (0.2 с).

</details>

Это последний урок темы. Дальше: примеры из [02_examples](../02_examples/) и
упражнения из [03_exercises](../03_exercises/README.md).

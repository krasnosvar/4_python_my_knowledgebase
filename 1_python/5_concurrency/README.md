# Тема 5. Конкурентность (Concurrency)

GIL, threading, multiprocessing, asyncio: когда что использовать, как
устроен event loop, синхронизация, конкурентный запуск задач, executors и
практические паттерны конкурентного I/O. Раздел раскрывает все нюансы
конкурентности в Python с учётом модели исполнения CPython.

## Зачем этот раздел

Типичный бэкенд-сервис большую часть времени не считает, а **ждёт**:
ответа БД, другого API, диска. Если обрабатывать запросы строго по одному,
сервис простаивает во время каждого ожидания. Конкурентность позволяет в
это время обслуживать другие запросы: от этого зависит, выдержит ли сервис
сотни одновременных пользователей.

После прохождения раздела вы сможете:
- осознанно выбирать между потоками, процессами и asyncio под конкретную
  задачу и профиль нагрузки (I/O-bound или CPU-bound);
- писать асинхронный код на `async`/`await` (на нём построены FastAPI,
  aiokafka, asyncpg и другие инструменты современного стека);
- избегать типичных ошибок: блокирующих вызовов в event loop, гонок
  данных check-then-act, утечек фоновых задач и зависших запросов.

Раздел начинается с объяснения простыми словами, что такое процесс, поток
и конкурентность, поэтому предварительного знакомства с темой не требуется.

## Что нужно знать заранее

- [2_functions_and_decorators](../2_functions_and_decorators/README.md) -
  функции как объекты, замыкания и контекстные менеджеры (`with`,
  `async with`).
- [3_oop](../3_oop/README.md) - классы (примитивы синхронизации и
  executors представляют собой объекты с методами).
- [4_iterators_generators](../4_iterators_generators/README.md) - корутины
  исторически выросли из генераторов; понимание генераторов помогает
  глубже понять работу `await`.

## Структура раздела

### Теория ([01_theory/](./01_theory/))

Порядок чтения выстроен строго от концепций к практике:
- [01_gil_and_execution_model.md](
  ./01_theory/01_gil_and_execution_model.md) -
  процесс, поток, конкурентность vs параллелизм; что такое GIL и его
  следствия для CPU- и I/O-bound кода; race condition и Lock.
- [02_threading_vs_multiprocessing_vs_asyncio.md](
  ./01_theory/02_threading_vs_multiprocessing_vs_asyncio.md) -
  таблица решений «что выбрать», к которой удобно возвращаться при
  архитектурном выборе инструмента.
- [03_asyncio_event_loop_coroutines.md](
  ./01_theory/03_asyncio_event_loop_coroutines.md) -
  `async def`/`await`, устройство event loop изнутри, `create_task`,
  почему CPU блокирует loop, отмена задач.
- [04_asyncio_sync_primitives.md](
  ./01_theory/04_asyncio_sync_primitives.md) -
  примитивы `Lock`, `Semaphore`, `Event`, `Condition` и очередь `Queue`.
- [05_running_many_coroutines.md](
  ./01_theory/05_running_many_coroutines.md) -
  конкурентный запуск: `gather`, `as_completed`, структурная
  конкурентность `TaskGroup` и группы ошибок `except*`.
- [06_concurrent_futures_and_executors.md](
  ./01_theory/06_concurrent_futures_and_executors.md) -
  пулы `ThreadPoolExecutor` и `ProcessPoolExecutor`, мост между async
  и блокирующим миром через `to_thread` и `run_in_executor`.
- [07_concurrency_patterns.md](
  ./01_theory/07_concurrency_patterns.md) -
  RateLimiter, фоновые задачи (fire-and-forget), Graceful Shutdown,
  файловый и сетевой I/O с таймаутами (`asyncio.timeout`).

### Практические примеры ([02_examples/](./02_examples/))

10 готовых к запуску демонстрационных скриптов:
- [01_threading_io_bound](
  ./02_examples/01_threading_io_bound/main.py) -
  ускорение I/O-bound задач через системные потоки `threading.Thread`.
- [02_multiprocessing_cpu_bound](
  ./02_examples/02_multiprocessing_cpu_bound/main.py) -
  обход GIL для параллельных вычислений на всех ядрах через `multiprocessing`.
- [03_asyncio_basics](
  ./02_examples/03_asyncio_basics/main.py) -
  базовый синтаксис `async def`/`await`, `create_task` и сравнение
  времени выполнения.
- [04_asyncio_sync_primitives](
  ./02_examples/04_asyncio_sync_primitives/main.py) -
  защита от гонок check-then-act с помощью `asyncio.Lock` и `asyncio.Queue`.
- [05_concurrent_coroutines_gather_ascompleted_taskgroup](
  ./02_examples/05_concurrent_coroutines_gather_ascompleted_taskgroup/main.py) -
  сравнение поведения `gather`, `as_completed` и `TaskGroup` при ошибках.
- [06_concurrent_futures_executors](
  ./02_examples/06_concurrent_futures_executors/main.py) -
  работа с пулами `ThreadPoolExecutor` и `ProcessPoolExecutor`.
- [07_run_in_executor_bridge](
  ./02_examples/07_run_in_executor_bridge/main.py) -
  вызов блокирующего синхронного кода и CPU-задач без заморозки event loop.
- [08_rate_limiter_pattern](
  ./02_examples/08_rate_limiter_pattern/main.py) -
  реализация ограничения частоты вызовов API (token bucket).
- [09_background_tasks_pattern](
  ./02_examples/09_background_tasks_pattern/main.py) -
  управление фоновыми задачами, перехват исключений и graceful shutdown.
- [10_concurrent_file_and_network_io](
  ./02_examples/10_concurrent_file_and_network_io/main.py) -
  конкурентная работа с файлами и TCP-сокетами под таймаутами.

### Упражнения ([03_exercises/](./03_exercises/))

8 практических заданий для закрепления материала:
- [01_threading_word_count](
  ./03_exercises/01_threading_word_count/main.py) -
  конкурентный подсчёт слов в документах через потоки и `threading.Lock`.
- [02_multiprocessing_prime_check](
  ./03_exercises/02_multiprocessing_prime_check/main.py) -
  параллельный поиск простых чисел через `multiprocessing.Pool`.
- [03_asyncio_fetch_many](
  ./03_exercises/03_asyncio_fetch_many/main.py) -
  конкурентный сбор данных из множества источников через `asyncio.gather`.
- [04_semaphore_limited_downloads](
  ./03_exercises/04_semaphore_limited_downloads/main.py) -
  ограничение параллелизма скачивания файлов через `asyncio.Semaphore`.
- [05_producer_consumer_queue](
  ./03_exercises/05_producer_consumer_queue/main.py) -
  конвейер поставщик-потребитель на базе `asyncio.Queue` с sentinel-маркерами.
- [06_taskgroup_error_handling](
  ./03_exercises/06_taskgroup_error_handling/main.py) -
  структурная конкурентность: `TaskGroup` и перехват через `except*`.
- [07_executor_bridge_cpu_task](
  ./03_exercises/07_executor_bridge_cpu_task/main.py) -
  вынос CPU-вычислений в `ProcessPoolExecutor` без остановки event loop.
- [08_rate_limited_api_client](
  ./03_exercises/08_rate_limited_api_client/main.py) -
  реализация асинхронного `RateLimiter` с контролем интервалов.

Эталонные решения расположены в каталоге
[04_exercises_answers/](./04_exercises_answers/).

## Как проходить

1. Начать с `01_gil_and_execution_model.md`: без понимания GIL причины
   выбора между `threading` и `multiprocessing` остаются неясными.
2. Изучить `02_threading_vs_multiprocessing_vs_asyncio.md`: это опорная
   таблица решений, полезная на протяжении всей работы.
3. Разобрать темы `asyncio` по порядку: event loop -> примитивы
   синхронизации -> запуск пачек корутин -> executors -> паттерны.
4. Выполнить упражнения по порядку: их сложность возрастает параллельно
   теоретическим урокам.

## Запуск примеров и упражнений

```bash
python 02_examples/03_asyncio_basics/main.py
python 03_exercises/03_asyncio_fetch_many/main.py
```

Для запуска упражнений требуется Python 3.11+ (используются
`asyncio.TaskGroup` и `except*`).

## Когда двигаться дальше

Когда вы можете уверенно обосновать выбор между threading, multiprocessing
и asyncio для конкретной задачи, объяснить механизм кооперативной
многозадачности event loop и умеете ограничивать параллелизм через
`Semaphore`, переходите к следующему разделу:
[6_standard_library](../6_standard_library/README.md).

# concurrent.futures: пулы потоков и процессов

Модуль стандартной библиотеки `concurrent.futures` предоставляет
унифицированный высокоуровневый интерфейс пулов воркеров поверх низкоуровневых
потоков `threading` и процессов `multiprocessing`.

Вместо ручного создания, запуска и отслеживания каждого отдельного потока
или процесса через `Thread.start()` / `Process.start()` мы работаем с
абстракцией **исполнителя (Executor)**:
- `executor.submit(fn, *args, **kwargs)` - ставит задачу в очередь пула и
  мгновенно возвращает объект `Future`;
- `executor.map(fn, *iterables)` - применяет функцию к последовательности
  аргументов аналогично встроенному `map()`, возвращая итератор результатов
  в порядке переданных элементов;
- `as_completed(futures)` - возвращает генератор, выдающий объекты `Future`
  по мере их готовности.

Объект **`Future`** в `concurrent.futures` представляет собой синхронный
контейнер отложенного результата. Его метод `f.result()` блокирует
текущий поток до завершения вычислений.

## ThreadPoolExecutor: пул потоков для блокирующего I/O

`ThreadPoolExecutor` поддерживает фиксированное число переиспользуемых
системных потоков. Задачи берутся из внутренней потокобезопасной очереди.

Применяется для I/O-bound задач при работе со сторонними синхронными
библиотеками (например, синхронными клиентами баз данных или системными
файловыми вызовами):

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import urllib.request

def fetch_status(url: str) -> tuple[str, int]:
    # Синхронный блокирующий сетевой запрос из стандартной библиотеки:
    req = urllib.request.Request(url, headers={"User-Agent": "PythonBot"})
    with urllib.request.urlopen(req, timeout=5) as resp:
        return url, resp.status

urls = [
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/201",
    "https://httpbin.org/status/202",
]

# Пул из 5 переиспользуемых потоков ОС:
with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(fetch_status, u) for u in urls]
    for f in as_completed(futures):
        url, status = f.result()
        print(f"{url} -> HTTP {status}")
```

Параметр `max_workers` задаёт размер пула. Для I/O-bound задач значение
`max_workers` часто устанавливают значительно выше числа физических ядер CPU
(например, 10-50), так как потоки не загружают процессор, а ждут ответа сети.

## ProcessPoolExecutor: пул процессов для CPU-bound вычислений

`ProcessPoolExecutor` реализует точно такой же интерфейс, но порождает пул
независимых процессов операционной системы, каждый из которых обладает
собственным интерпретатором и собственным GIL:

```python
from concurrent.futures import ProcessPoolExecutor
import time

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    numbers = [100_003 + i for i in range(100)]

    # По умолчанию max_workers равен числу доступных ядер CPU:
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(is_prime, numbers))

    print(f"Проверено чисел: {len(results)}, простых: {sum(results)}")
```

Ограничения `ProcessPoolExecutor`:
- **Сериализация (`pickle`)**: аргументы функций и возвращаемые значения
  сериализуются в байты для передачи через IPC. Нельзя передавать сокеты,
  открытые файлы, генераторы и функции-лямбды.
- **Накладные расходы**: порождение процесса и сериализация требуют
  ощутимого времени. Для мелких функций на несколько миллисекунд оверхед
  на IPC превысит выигрыш от параллелизма.

## Мост между asyncio и блокирующим кодом

В асинхронном приложении нельзя выполнять блокирующие системные вызовы
или тяжёлые вычисления напрямую: они заблокируют единственный поток event
loop.

Для интеграции синхронного кода в `asyncio` есть два основных инструмента:

### 1. asyncio.to_thread (современный способ, Python 3.9+)

Для запуска синхронных I/O-функций в отдельном системном потоке
используется высокоуровневая корутина `asyncio.to_thread`:

```python
import asyncio
import time

def blocking_io(filename: str) -> str:
    # Имитация долгого чтения файла или синхронного SDK:
    time.sleep(0.5)
    return f"контент_{filename}"

async def main() -> None:
    # Выполняется в стандартном ThreadPoolExecutor, не блокируя loop:
    data = await asyncio.to_thread(blocking_io, "report.pdf")
    print(f"Прочитано: {data}")

asyncio.run(main())
```

### 2. loop.run_in_executor: гибкий запуск в потоках и процессах

Низкоуровневый метод `loop.run_in_executor(executor, func, *args)` принимает
конкретный исполнитель:
- `None` в качестве первого аргумента использует дефолтный пул потоков
  цикла событий (эквивалентно `asyncio.to_thread`);
- Экземпляр `ProcessPoolExecutor` позволяет вынести тяжёлые CPU-вычисления
  в отдельный процесс, сохраняя цикл событий отзывчивым.

Пример выноса тяжёлых вычислений из async-кода:

```python
import asyncio
from concurrent.futures import ProcessPoolExecutor
import time

def heavy_calc(n: int) -> int:
    return sum(i * i for i in range(n))

async def ticker() -> None:
    for i in range(5):
        print(f"Тик event loop {i}...")
        await asyncio.sleep(0.05)

async def main() -> None:
    loop = asyncio.get_running_loop()

    # Запускаем пул процессов:
    with ProcessPoolExecutor() as pool:
        # Запускаем тяжёлую задачу в пуле процессов без блокировки loop:
        calc_task = loop.run_in_executor(pool, heavy_calc, 10_000_000)

        # Пока процесс считает, event loop свободно обрабатывает корутины:
        await asyncio.gather(calc_task, ticker())
        result = await calc_task
        print(f"Результат вычислений: {result}")

if __name__ == "__main__":
    asyncio.run(main())
```

Этот паттерн напрямую готовит вас к упражнению
`07_executor_bridge_cpu_task`.

### Именованные аргументы и functools.partial

Метод `loop.run_in_executor` принимает только позиционные аргументы `*args`.
Если вызываемая функция требует именованных параметров (keyword arguments),
используйте `functools.partial` (подробнее о нём рассказано в
[partial](../../6_standard_library/01_theory/02_functools_itertools_extra.md)):

```python
from functools import partial

# partial фиксирует именованные аргументы:
bound_func = partial(fetch_status, timeout=10)
result = await loop.run_in_executor(None, bound_func, "https://example.com")
```

## Сводная таблица пулов

| Сценарий | Инструмент | Механизм |
|---|---|---|
| Блокирующий I/O (синхронно) | `ThreadPoolExecutor` | Системные потоки |
| CPU-расчёты (синхронно) | `ProcessPoolExecutor` | Процессы ОС |
| Блокирующий I/O в `asyncio` | `asyncio.to_thread` | Дефолтный поток |
| CPU-расчёты в `asyncio` | `run_in_executor` | Внешний процесс |

---

## Проверить понимание

1. Чем `asyncio.to_thread(func, arg)` отличается от прямого вызова `func(arg)`
   внутри асинхронной функции?
2. Почему для выноса тяжёлой математической функции из `asyncio` нужно
   использовать `ProcessPoolExecutor`, а не стандартный `ThreadPoolExecutor`?

<details>
<summary>Разбор</summary>

1. Прямой вызов `func(arg)` исполнится синхронно в единственном потоке
   цикла событий и заморозит обработку всех остальных задач на время
   своего выполнения. Вызов `asyncio.to_thread` делегирует задачу
   отдельному системному потоку операционной системы из пула, немедленно
   возвращая корутину для `await`. Цикл событий продолжает свободно
   обрабатывать другие сетевые события.
2. В CPython действует GIL. Потоки из `ThreadPoolExecutor` делят один и тот
   же GIL. Если запустить тяжёлые чистые вычисления в потоке, он монополизирует
   GIL или будет постоянно конкурировать за него с основным потоком, не
   давая ускорения и тормозя event loop. `ProcessPoolExecutor` создаёт
   независимые процессы со своим GIL, позволяя задействовать свободные ядра CPU.

</details>

Дальше: практические паттерны конкурентного ввода-вывода в
[следующем уроке](./07_concurrency_patterns.md).

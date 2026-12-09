# Практические упражнения: Конкурентность (Concurrency)

В этом каталоге собрано 8 практических упражнений, закрепляющих темы
раздела: от многопоточности и многопроцессорности до корутин `asyncio`,
структурной конкурентности `TaskGroup` и инженерных паттернов.

## Как выполнять упражнения

Каждое упражнение оформлено в виде автономного скрипта `main.py` в отдельной
папке:
1. Откройте файл упражнения `03_exercises/<номер_задания>/main.py`.
2. Найдите блок функции с маркером `# TODO:`.
3. Напишите реализацию вместо строки `raise NotImplementedError`.
4. Запустите скрипт через `python` из корня репозитория или текущего
   каталога. Встроенная функция проверки выведет статус проверок:
   `PASS: ...` и итоговую строку `N/N проверок пройдено`.
5. Если решение вызывает затруднения, сверьтесь с эталонным кодом в каталоге
   `04_exercises_answers/<номер_задания>/main.py`.

Для всех упражнений с `asyncio` и `TaskGroup` требуется Python 3.11+.

---

## Список упражнений

### 1. `01_threading_word_count` - Подсчёт слов в потоках

- **Файл**: [main.py](./01_threading_word_count/main.py)
- **Ответ**: [main.py](../04_exercises_answers/01_threading_word_count/main.py)
- **Концепция**: I/O-bound многопоточность через `threading.Thread` и
  потокобезопасный сбор результатов под защитой `threading.Lock`.
- **Задача**: запустить отдельный поток на каждый документ, сымитировать
  сетевое чтение (`time.sleep`), подсчитать количество слов в каждом
  документе и безопасно прибавить результат к общей сумме.
- **Команда запуска**:
```bash
python 03_exercises/01_threading_word_count/main.py
```

### 2. `02_multiprocessing_prime_check` - Параллельный поиск простых чисел

- **Файл**: [main.py](./02_multiprocessing_prime_check/main.py)
- **Ответ**:
  [main.py](../04_exercises_answers/02_multiprocessing_prime_check/main.py)
- **Концепция**: CPU-bound параллелизм через `multiprocessing.Pool` в обход
  GIL на всех доступных ядрах процессора (`cpu_count()`).
- **Задача**: распределить проверку списка больших чисел на простоту
  по пулу процессов через `pool.map()` и вернуть суммарное число простых.
- **Команда запуска**:
```bash
python 03_exercises/02_multiprocessing_prime_check/main.py
```

### 3. `03_asyncio_fetch_many` - Конкурентные запросы через gather

- **Файл**: [main.py](./03_asyncio_fetch_many/main.py)
- **Ответ**: [main.py](../04_exercises_answers/03_asyncio_fetch_many/main.py)
- **Концепция**: базовый конкурентный запуск пачки корутин в одном
  системном потоке через `asyncio.gather`.
- **Задача**: сымитировать 20 асинхронных HTTP-запросов и запустить их
  одновременно, сократив общее время выполнения с 2 секунд до ~0.1 с.
- **Команда запуска**:
```bash
python 03_exercises/03_asyncio_fetch_many/main.py
```

### 4. `04_semaphore_limited_downloads` - Ограничение параллелизма

- **Файл**: [main.py](./04_semaphore_limited_downloads/main.py)
- **Ответ**:
  [main.py](../04_exercises_answers/04_semaphore_limited_downloads/main.py)
- **Концепция**: ограничение числа одновременно выполняемых корутин с
  помощью `asyncio.Semaphore`.
- **Задача**: скачать 20 файлов конкурентно, но удерживая не более 3
  активных скачиваний одновременно (`async with sem:`).
- **Команда запуска**:
```bash
python 03_exercises/04_semaphore_limited_downloads/main.py
```

### 5. `05_producer_consumer_queue` - Очередь Producer/Consumer

- **Файл**: [main.py](./05_producer_consumer_queue/main.py)
- **Ответ**:
  [main.py](../04_exercises_answers/05_producer_consumer_queue/main.py)
- **Концепция**: асинхронный конвейер задач на `asyncio.Queue` с
  механизмом обратного давления (`maxsize`) и корректной остановкой.
- **Задача**: продюсер генерирует числа от 0 до 49 и раскладывает по
  очереди, а затем отправляет маркеры `None` по числу консьюмеров. Три
  консьюмера разбирают очередь, вычисляют квадраты и вызывают `task_done()`.
- **Команда запуска**:
```bash
python 03_exercises/05_producer_consumer_queue/main.py
```

### 6. `06_taskgroup_error_handling` - Структурная конкурентность

- **Файл**: [main.py](./06_taskgroup_error_handling/main.py)
- **Ответ**:
  [main.py](../04_exercises_answers/06_taskgroup_error_handling/main.py)
- **Концепция**: контекстный менеджер `asyncio.TaskGroup` и синтаксис
  перехвата групп исключений `except*` (Python 3.11+).
- **Задача**: запустить в группе долгие задачи и одну аварийную; убедиться,
  что при ошибке одной задачи все остальные автоматически отменяются,
  а ошибка перехватывается через `except* ValueError as eg:`.
- **Команда запуска**:
```bash
python 03_exercises/06_taskgroup_error_handling/main.py
```

### 7. `07_executor_bridge_cpu_task` - Мост между asyncio и ProcessPool

- **Файл**: [main.py](./07_executor_bridge_cpu_task/main.py)
- **Ответ**:
  [main.py](../04_exercises_answers/07_executor_bridge_cpu_task/main.py)
- **Концепция**: вынос тяжёлых CPU-расчётов из корутины во внешний
  процесс через `loop.run_in_executor(ProcessPoolExecutor, ...)`.
- **Задача**: выполнить тяжёлый расчёт суммы квадратов в процессе, не
  заморозив event loop; доказать работу loop параллельными тиками таймера.
- **Команда запуска**:
```bash
python 03_exercises/07_executor_bridge_cpu_task/main.py
```

### 8. `08_rate_limited_api_client` - Rate Limiter (Token Bucket)

- **Файл**: [main.py](./08_rate_limited_api_client/main.py)
- **Ответ**:
  [main.py](../04_exercises_answers/08_rate_limited_api_client/main.py)
- **Концепция**: ограничение частоты запросов во времени через контроль
  временных меток `time.monotonic()`, интервалы и `asyncio.Lock`.
- **Задача**: реализовать класс `RateLimiter` с методом `acquire()`,
  чтобы 12 конкурентных вызовов API выполнялись со скоростью не чаще
  4 запросов в секунду (интервал >= 0.25 с).
- **Команда запуска**:
```bash
python 03_exercises/08_rate_limited_api_client/main.py
```

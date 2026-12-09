# Тема 9. Python изнутри (Under The Hood)

Как устроен эталонный интерпретатор CPython изнутри: модель памяти и подсчёт
ссылок (`ob_refcnt`), переиспользование неизменяемых объектов и внутреннее
устройство коллекций `list`/`dict`/`set`, сборщик циклических ссылок и поколения
GC (`gc`, `weakref`), компиляция в байткод и модуль `dis`, профилирование
времени и памяти (`cProfile`, `timeit`, `tracemalloc`), а также развитие
рантайма CPython 3.11-3.14 и альтернативные реализации (PyPy, GraalPy,
MicroPython).

## Зачем этот раздел

В предыдущих разделах не раз встречались отсылки к `9_under_the_hood`: почему
существует GIL, откуда берутся утечки памяти при живых ссылках, почему поиск в
`dict`/`set` работает за `O(1)`, а списковое включение обгоняет цикл с
`append()`. Здесь все эти «почему» складываются в единую картину работы
виртуальной машины.

Практическая польза двойная:
- вы сможете **находить** реальные узкие места по времени и памяти штатными
  инструментами (`cProfile`, `timeit`, `tracemalloc`) вместо гадания на глаз;
- вы сможете **объяснять** поведение Python, которое иначе кажется магией:
  немедленное уничтожение объектов по `refcount == 0`, застрявшие циклы ссылок,
  разницу между `LOAD_FAST` и `LOAD_GLOBAL` и цену отказа от GIL.

## Что нужно знать заранее

- [1_python_fundamentals](../1_python_fundamentals/README.md) - переменные как
  имена-ссылки, изменяемость, `is` против `==` и базовые коллекции
  ([05_collections](../1_python_fundamentals/05_collections/README.md)).
- [2_functions_and_decorators](../2_functions_and_decorators/README.md) -
  области видимости `LEGB` и замыкания (разбираются на уровне байткода).
- [3_oop](../3_oop/README.md) - классы и магические методы (в примерах со
  сборщиком мусора используется финализатор `__del__`).
- [5_concurrency](../5_concurrency/README.md) - потоки и GIL: здесь
  объясняется, как именно GIL связан с защитой счётчика ссылок `ob_refcnt`.

## Структура раздела

- **[01_theory/](./01_theory/)** - теория (читать последовательно):
  - `01_memory_model_refcounting.md`
    ([открыть](./01_theory/01_memory_model_refcounting.md)) - стек и куча,
    заголовок `PyObject`, `sys.getsizeof()`, кэш малых `int`, интернирование
    строк, внутреннее устройство `list`/`dict`/`set`, подсчёт ссылок
    `ob_refcnt`, связь с GIL и проблема циклических ссылок.
  - `02_garbage_collector_generations.md`
    ([открыть](./01_theory/02_garbage_collector_generations.md)) - зачем нужен
    трассирующий `gc` поверх подсчёта ссылок, `gc.is_tracked()`, поколения
    `0/1/2`, алгоритм поиска изолированных циклов и устранение циклов через
    `weakref`.
  - `03_bytecode_and_dis.md`
    ([открыть](./01_theory/03_bytecode_and_dis.md)) - компиляция в байткод,
    стековая виртуальная машина, чтение `dis.dis()`, разбор `LOAD_FAST` против
    `LOAD_GLOBAL`, `CONTAINS_OP` и `LIST_APPEND`, а также программный анализ
    через `dis.get_instructions()` и `func.__code__`.
  - `04_profiling_cprofile_timeit_tracemalloc.md`
    ([открыть](./01_theory/04_profiling_cprofile_timeit_tracemalloc.md)) -
    поиск медленных функций через `cProfile` и `pstats.Stats`, честные
    микробенчмарки на `timeit` и поиск утечек памяти сравнением снимков
    `tracemalloc`.
  - `05_alternative_implementations.md`
    ([открыть](./01_theory/05_alternative_implementations.md)) -
    специализирующийся интерпретатор и JIT в CPython 3.11-3.14,
    субинтерпретаторы и free-threaded сборка без GIL (`python3.14t`), сравнение
    с PyPy, GraalPy и MicroPython.
- **[02_examples/](./02_examples/)** - 6 самодостаточных примеров кода:
  - `01_refcounting_demo`
    ([main.py](./02_examples/01_refcounting_demo/main.py)) - размер объектов
    через `sys.getsizeof()`, кэш малых `int`, дельта `sys.getrefcount()` и
    мгновенный вызов `__del__`.
  - `02_gc_generations_demo`
    ([main.py](./02_examples/02_gc_generations_demo/main.py)) - цикл взаимных
    ссылок, принудительная сборка `gc.collect()`, разрыв цикла через
    `weakref.ref` и проверка `gc.is_tracked()`.
  - `03_dis_bytecode_demo`
    ([main.py](./02_examples/03_dis_bytecode_demo/main.py)) - инспекция
    байткода и атрибутов `__code__`, сравнение цепочки `or` и проверки `in` по
    константному кортежу.
  - `04_profiling_cprofile_demo`
    ([main.py](./02_examples/04_profiling_cprofile_demo/main.py)) -
    профилирование через `cProfile.Profile()` и `pstats.Stats`, сравнение
    лёгкой и тяжёлой функции по `tottime` и `cumtime`.
  - `05_timeit_benchmark_demo`
    ([main.py](./02_examples/05_timeit_benchmark_demo/main.py)) - замер
    скорости конкатенации строк через `+=` против `"".join()` с помощью
    `timeit.timeit()`.
  - `06_tracemalloc_demo`
    ([main.py](./02_examples/06_tracemalloc_demo/main.py)) - поиск самых
    тяжёлых строк по памяти (`take_snapshot()`) и вычисление прироста памяти
    между двумя снимками (`compare_to()`).
- **[03_exercises/](./03_exercises/)** - 6 практических задач с автопроверками
  (подробное описание в [03_exercises/README.md](./03_exercises/README.md)):
  - `01_track_refcount_of_object`
    ([main.py](./03_exercises/01_track_refcount_of_object/main.py)) -
    отслеживание изменений счётчика ссылок объекта через `sys.getrefcount()`.
  - `02_find_and_break_reference_cycle`
    ([main.py](./03_exercises/02_find_and_break_reference_cycle/main.py)) -
    сборка циклической ссылки через `gc.collect()` и переписывание связей на
    `weakref.ref`.
  - `03_disassemble_and_compare_functions`
    ([main.py](./03_exercises/03_disassemble_and_compare_functions/main.py)) -
    подсчёт числа байткод-инструкций функции через `dis.get_instructions()`.
  - `04_profile_slow_function`
    ([main.py](./03_exercises/04_profile_slow_function/main.py)) - программный
    поиск самой медленной функции по `tottime` в словаре
    `pstats.Stats(profiler).stats`.
  - `05_benchmark_two_implementations_timeit`
    ([main.py](./03_exercises/05_benchmark_two_implementations_timeit/main.py))
    - расчёт ускорения `set` относительно `list` на операции `in` через
    `timeit.timeit()`.
  - `06_find_memory_leak_tracemalloc`
    ([main.py](./03_exercises/06_find_memory_leak_tracemalloc/main.py)) -
    обнаружение строки кода с утечкой памяти через `tracemalloc` и
    `compare_to()`.
- **[04_exercises_answers/](./04_exercises_answers/)** - эталонные решения всех
  6 задач.

## Как проходить раздел

1. Прочитайте уроки `01` и `02` про устройство памяти, `ob_refcnt` и сборщик
   циклов, запустите примеры `01` и `02` и решите упражнения `01` и `02`.
2. Изучите урок `03` про байткод и `dis`, запустите пример `03` и выполните
   упражнение `03`.
3. Прочитайте урок `04` про профилирование, изучите примеры `04`-`06` и решите
   упражнения `04`-`06`.
4. Завершите раздел обзорным уроком `05` про развитие CPython и альтернативные
   рантаймы.

## Запуск примеров и упражнений

```bash
python3 02_examples/01_refcounting_demo/main.py
python3 03_exercises/01_track_refcount_of_object/main.py
```

## Когда двигаться дальше

Когда вы можете объяснить, почему изолированный цикл ссылок не удаляется
счётчиком `ob_refcnt` и как его избежать через `weakref`, умеете прочитать
вывод `dis.dis()`, найти самую медленную функцию через `cProfile`, сравнить две
реализации через `timeit` и вычислить растущую по памяти строку через
`tracemalloc` - блок ядра языка Python (`1_python`) полностью освоен. Дальше
переходите к [2_data_and_messaging](../../2_data_and_messaging/README.md) и
[3_web_frameworks](../../3_web_frameworks/README.md), где эти знания работают в
реальных backend-сервисах.

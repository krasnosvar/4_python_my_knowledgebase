# Упражнения: Python изнутри (`9_under_the_hood`)

Каждое упражнение находится в отдельной подпапке и представляет собой
самодостаточный скрипт `main.py` с пометкой `TODO` и встроенными проверками.
Пока функция не реализована, запуск скрипта завершается ошибкой
`NotImplementedError`. Когда решение написано верно, скрипт выводит отчёт вида
`N/N проверок пройдено`.

## Список упражнений

1. **01_track_refcount_of_object**
   ([main.py](./01_track_refcount_of_object/main.py))
   - **Чему учит**: работе с `sys.getrefcount(obj)` и проверке того, как
     количество сильных ссылок на объект растёт при присваивании и добавлении в
     список и уменьшается при `del` и `clear()`.
   - **Теория**:
     [урок 01](../01_theory/01_memory_model_refcounting.md).
2. **02_find_and_break_reference_cycle**
   ([main.py](./02_find_and_break_reference_cycle/main.py))
   - **Чему учит**: воспроизведению циклической ссылки, которую не может убрать
     обычный подсчёт ссылок при `gc.disable()`, принудительной сборке через
     `gc.collect()` и устранению цикла с помощью слабых ссылок `weakref.ref`.
   - **Теория**:
     [урок 02](../01_theory/02_garbage_collector_generations.md).
3. **03_disassemble_and_compare_functions**
   ([main.py](./03_disassemble_and_compare_functions/main.py))
   - **Чему учит**: программному анализу байткода функции с помощью итератора
     `dis.get_instructions(func)` и подсчёту числа инструкций двух разных
     реализаций.
   - **Теория**:
     [урок 03](../01_theory/03_bytecode_and_dis.md).
4. **04_profile_slow_function**
   ([main.py](./04_profile_slow_function/main.py))
   - **Чему учит**: запуску профилировщика `cProfile.Profile()` в коде и
     программному разбору словаря `pstats.Stats(profiler).stats` для поиска
     функции с наибольшим собственным временем `tottime`.
   - **Теория**:
     [урок 04](../01_theory/04_profiling_cprofile_timeit_tracemalloc.md).
5. **05_benchmark_two_implementations_timeit**
   ([main.py](./05_benchmark_two_implementations_timeit/main.py))
   - **Чему учит**: микробенчмаркингу через `timeit.timeit(func, number=...)` и
     расчёту кратности ускорения проверки `x in DATA_SET` (`O(1)`) против
     `x in DATA_LIST` (`O(n)`).
   - **Теория**:
     [урок 04](../01_theory/04_profiling_cprofile_timeit_tracemalloc.md).
6. **06_find_memory_leak_tracemalloc**
   ([main.py](./06_find_memory_leak_tracemalloc/main.py))
   - **Чему учит**: снятию двух слепков памяти (`tracemalloc.take_snapshot()`)
     до и после вызова функции и поиску строки с наибольшим приростом памяти
     через `snapshot2.compare_to(snapshot1, "lineno")`.
   - **Теория**:
     [урок 04](../01_theory/04_profiling_cprofile_timeit_tracemalloc.md).

## Как запускать и проверять

Запуск упражнения (из корня раздела `1_python/9_under_the_hood/`):

```bash
python3 03_exercises/01_track_refcount_of_object/main.py
```

Запуск эталонного решения для сверки:

```bash
python3 04_exercises_answers/01_track_refcount_of_object/main.py
```

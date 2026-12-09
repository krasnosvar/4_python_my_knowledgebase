# Упражнения: итераторы и генераторы

Каждый файл - самостоятельная задача с `# TODO:` внутри и встроенной
самопроверкой.

Запуск задачи:

```bash
python 03_exercises/01_custom_iterator_class.py
```

Пока `TODO` не реализован, скрипт выбросит `NotImplementedError`. После
реализации самопроверка выведет `PASS` или `FAIL` с пояснением.

## Список упражнений

1. [01_custom_iterator_class.py](./01_custom_iterator_class.py) - класс
   итератора с методами `__iter__` и `__next__`.
2. [02_fibonacci_generator.py](./02_fibonacci_generator.py) - бесконечный
   генератор чисел Фибоначчи с оператором `yield`.
3. [03_yield_from_flatten.py](./03_yield_from_flatten.py) - уплощение
   вложенных структур произвольной глубины через `yield from`.
4. [04_lazy_pipeline.py](./04_lazy_pipeline.py) - ленивый конвейер
   потоковой обработки данных без промежуточных списков.
5. [05_generator_expression_stats.py
   ](./05_generator_expression_stats.py) - генераторные выражения в
   агрегирующих функциях.
6. [06_itertools_groupby.py](./06_itertools_groupby.py) - группировка
   соседних элементов через `itertools.groupby`.
7. [07_itertools_islice_pagination.py
   ](./07_itertools_islice_pagination.py) - пагинация бесконечного
   потока с помощью `itertools.islice`.
8. [08_generator_send_coroutine.py](./08_generator_send_coroutine.py) -
   генератор-корутина с передачей значений через метод `send()`.

Эталонные решения находятся в `04_exercises_answers/` под теми же именами
файлов.

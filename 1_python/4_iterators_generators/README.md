# Тема 4. Итераторы и генераторы (Iterators & Generators)

Этот раздел посвящён протоколу итератора, генераторным функциям (`yield`),
ленивым вычислениям и модулю `itertools` - инструментам, которые позволяют
обрабатывать данные потоково, не загружая всё в память сразу.

## Зачем этот раздел

В реальных приложениях объёмы данных часто измеряются гигабайтами:
логи, дампы баз данных, выгрузки из внешних API. Если попытаться загрузить
такой массив в список целиком, программа исчерпает память. Генераторы
позволяют построить потоковый конвейер: данные читаются и преобразуются
строго по одному элементу - память не растёт вместе с общим объёмом.
Кроме того, синтаксис `for`, списковые включения и конструкции `yield`
активно используются во всём экосистеме Python.

## Что нужно знать заранее

- [1_python_fundamentals](../1_python_fundamentals/README.md) - коллекции и
  включения
  ([05_collections](../1_python_fundamentals/05_collections/README.md)).
- [2_functions_and_decorators](../2_functions_and_decorators/README.md) -
  функции как объекты первого класса и замыкания.
- [3_oop](../3_oop/README.md) - классы и dunder-методы: собственный
  итератор пишется как класс с методами `__iter__` и `__next__`.

## Структура раздела

* **[01_theory/](./01_theory/)** - теория (читать по порядку):
    * [01_iterator_protocol.md](./01_theory/01_iterator_protocol.md) -
      протокол итератора: `__iter__`/`__next__`, разница между iterable и
      iterator, внутреннее устройство цикла `for`, одноразовость.
    * [02_generators_and_yield.md
      ](./01_theory/02_generators_and_yield.md) - генераторные функции,
      `yield`, сохранение состояния стека, методы `send`/`close`/`throw`.
    * [03_yield_from_and_subgenerators.md
      ](./01_theory/03_yield_from_and_subgenerators.md) - делегирование
      итерации через `yield from`, проброс значений и исключений.
    * [04_laziness_and_memory.md
      ](./01_theory/04_laziness_and_memory.md) - ленивые вычисления,
      замеры памяти в `sys.getsizeof`, выбор между генератором и списком.
    * [05_generator_expressions.md
      ](./01_theory/05_generator_expressions.md) - выражения в круглых
      скобках против list comprehension, опускание внешних скобок.
    * [06_itertools.md](./01_theory/06_itertools.md) - модуль `itertools`:
      `chain`, `islice`, `groupby`, `tee`, бесконечные генераторы.
    * [07_generator_based_coroutines.md
      ](./01_theory/07_generator_based_coroutines.md) - генераторы как
      корутины через `send()`, прайминг, связь с `async`/`await`.
* **[02_examples/](./02_examples/)** - практические примеры:
    * [01_cli_utilities.py](./02_examples/01_cli_utilities.py) -
      потоковая обработка логов через генераторный конвейер.
    * [02_system_infrastructure.py
      ](./02_examples/02_system_infrastructure.py) - замеры памяти,
      объединение потоков через `chain` и пагинация через `islice`.
    * [03_product_backend.py](./02_examples/03_product_backend.py) -
      класс-итератор для API и `yield from` для каталога товаров.
* **[03_exercises/](./03_exercises/)** - задачи с автопроверкой:
    * `01_custom_iterator_class` - итератор с `__iter__`/`__next__`.
    * `02_fibonacci_generator` - генератор чисел Фибоначчи.
    * `03_yield_from_flatten` - уплощение вложенного списка.
    * `04_lazy_pipeline` - ленивый пайплайн потоковой обработки.
    * `05_generator_expression_stats` - статистика через генераторы.
    * `06_itertools_groupby` - группировка записей через `groupby`.
    * `07_itertools_islice_pagination` - пагинация через `islice`.
    * `08_generator_send_coroutine` - аккумулятор на основе `send()`.
* **[04_exercises_answers/](./04_exercises_answers/)** - эталонные решения.

## Как проходить тему

1. Прочитайте теорию по порядку, начиная с
   [01_iterator_protocol.md](./01_theory/01_iterator_protocol.md).
2. Запустите и изучите примеры из `02_examples/`:
   ```bash
   python 02_examples/01_cli_utilities.py
   ```
3. Выполните задачи в `03_exercises/`. Запустите файл для проверки:
   ```bash
   python 03_exercises/01_custom_iterator_class.py
   ```
4. Сверьтесь с эталонными ответами в `04_exercises_answers/`.

## Когда двигаться дальше

Когда можете без подсказок реализовать собственный класс-итератор,
построить потоковый конвейер на генераторах без лишних списков в памяти
и объяснить, почему генератору требуется инициализация перед `send()`, -
переходите к разделу [5_concurrency](../5_concurrency/README.md).

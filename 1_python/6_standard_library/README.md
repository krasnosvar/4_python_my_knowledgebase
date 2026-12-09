# Тема 6. Стандартная библиотека (Standard Library)

Обзорный проход по важной части стандартной библиотеки Python:
`collections`, `functools`/`itertools` (сверх базового), `datetime`/`zoneinfo`,
`re`, `json`/`csv`, `pathlib`/`os`, `logging`.

## Зачем этот раздел

Стандартная библиотека устанавливается вместе с Python и решает множество
повседневных задач без сторонних пакетов: посчитать частоты слов, работать
с датами и часовыми поясами, разобрать лог регулярным выражением, прочитать
JSON/CSV, пройтись по файлам в папке, писать логи вместо `print`. Тот, кто
не знает стандартную библиотеку, пишет руками то, что уже есть (и обычно
с ошибками: особенно с датами и часовыми поясами). После раздела вы
будете знать, какой готовый инструмент взять для типовой задачи, и
избегать его классических ловушек.

## Что нужно знать заранее

- [1_python_fundamentals](../1_python_fundamentals/) - коллекции
  (`list`/`dict`/`tuple`/`set`, comprehensions), функции, исключения,
  `import`.
- [2_functions_and_decorators](../2_functions_and_decorators/) - функции как
  объекты (для `lru_cache`, `partial`) и контекст-менеджеры (`with`).
- [4_iterators_generators](../4_iterators_generators/) - ленивые итераторы:
  на них построен `itertools`.

## Структура раздела

- **[01_theory/](./01_theory/)** - теория:
  - [01_collections_module.md](./01_theory/01_collections_module.md) -
    специализированные контейнеры (`Counter`, `defaultdict`, `deque`,
    `namedtuple`).
  - [02_functools_itertools_extra.md](
    ./01_theory/02_functools_itertools_extra.md) -
    кэширование, `partial`, комбинаторные рецепты `itertools`.
  - [03_datetime_time_timezones.md](./01_theory/03_datetime_time_timezones.md)
    - даты, время и часовые пояса без типичных ошибок.
  - [04_re_regular_expressions.md](./01_theory/04_re_regular_expressions.md)
    - регулярные выражения: шпаргалка по синтаксису и функции `re`.
  - [05_json_csv_serialization.md](./01_theory/05_json_csv_serialization.md)
    - сериализация в JSON и CSV.
  - [06_pathlib_os_filesystem.md](./01_theory/06_pathlib_os_filesystem.md)
    - пути, файлы и папки через `pathlib`/`os`.
  - [07_logging_basics.md](./01_theory/07_logging_basics.md) - логирование
    вместо `print`.
- **[02_examples/](./02_examples/)** - runnable-примеры на каждую тему:
  - [01_collections_toolkit](./02_examples/01_collections_toolkit/main.py) -
    работа с `Counter`, `defaultdict`, `deque`, `namedtuple`.
  - [02_functools_itertools_extra](
    ./02_examples/02_functools_itertools_extra/main.py) -
    частичное применение `partial`, кэширование и генераторы.
  - [03_datetime_timezones](./02_examples/03_datetime_timezones/main.py) -
    часовые пояса с `zoneinfo` и арифметика дат с `timedelta`.
  - [04_regex_patterns](./02_examples/04_regex_patterns/main.py) -
    поиск по шаблонам `re`, именованные группы и флаги.
  - [05_json_csv_io](./02_examples/05_json_csv_io/main.py) -
    чтение и запись файлов JSON и CSV.
  - [06_pathlib_os_walk](./02_examples/06_pathlib_os_walk/main.py) -
    файловые операции через `pathlib` и рекурсивный `os.walk`.
  - [07_logging_setup](./02_examples/07_logging_setup/main.py) -
    настройка обработчиков логов, форматирования и уровней.
- **[03_exercises/](./03_exercises/)** - 7 упражнений с `TODO`:
  - [01_word_frequency_counter](
    ./03_exercises/01_word_frequency_counter/main.py) -
    подсчёт частоты слов с помощью `collections.Counter`.
  - [02_memoized_fibonacci](
    ./03_exercises/02_memoized_fibonacci/main.py) -
    мемоизация вычислений с помощью `functools.lru_cache`.
  - [03_parse_iso_dates](
    ./03_exercises/03_parse_iso_dates/main.py) -
    разбор ISO-дат и перевод в часовой пояс UTC через `zoneinfo`.
  - [04_log_parser_regex](
    ./03_exercises/04_log_parser_regex/main.py) -
    извлечение полей строки лога через регулярные выражения `re`.
  - [05_json_csv_roundtrip](
    ./03_exercises/05_json_csv_roundtrip/main.py) -
    экспорт и импорт пользователей в форматах JSON и CSV.
  - [06_directory_report](
    ./03_exercises/06_directory_report/main.py) -
    сбор статистики файлов по расширениям через `pathlib`.
  - [07_configure_app_logger](
    ./03_exercises/07_configure_app_logger/main.py) -
    создание и конфигурация логгера приложения с обработчиками.
- **[04_exercises_answers/](./04_exercises_answers/)** - готовые решения.

## Как проходить

Темы независимы друг от друга: можно проходить в любом порядке, но
логичнее по номерам: от контейнеров и функциональных инструментов
(используются почти в любом коде) к более прикладным темам (даты,
regex, сериализация, файлы, логирование).

## Запуск примеров и упражнений

```bash
python 02_examples/01_collections_toolkit/main.py
python 03_exercises/01_word_frequency_counter/main.py
```

## Когда двигаться дальше

Когда можете без подсказок посчитать частоты через `Counter`, создать
дату с часовым поясом и сравнить её с другой, разобрать строку лога
регулярным выражением, прочитать/записать JSON и CSV, обойти папку через
`pathlib` и настроить логгер с уровнем и форматом - переходите к
[7_testing](../7_testing/): там многие из этих модулей (`pathlib`,
временные файлы, `datetime`) понадобятся в тестах.

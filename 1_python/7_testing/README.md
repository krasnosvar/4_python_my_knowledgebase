# Тема 7. Тестирование (Testing)

pytest как стандарт де-факто: структура тестов, fixtures, parametrize,
mocks (`unittest.mock`, `monkeypatch`), маркеры, покрытие тестами
(`coverage`), сравнение с `unittest` из стандартной библиотеки.

## Зачем этот раздел

До сих пор правильность кода проверялась запуском и чтением вывода
глазами - и в упражнениях этой базы встроенной функцией `_self_check()`.
Автотесты делают то же самое систематически: одна команда за секунды
проверяет сотни сценариев после каждой правки. Без них любой рефакторинг
рискован, а баги находят пользователи. В командной разработке код без
тестов обычно просто не принимают на ревью. После раздела вы сможете
писать тесты на pytest, изолировать код от БД/сети через моки, проверять
много входных данных одним тестом и понимать, что на самом деле значит
процент покрытия.

## Что нужно знать заранее

- [1_python_fundamentals](../1_python_fundamentals/) - функции, исключения,
  `import`.
- [2_functions_and_decorators](../2_functions_and_decorators/) - декораторы
  (`@pytest.fixture`, `@pytest.mark...`) и `with` (`pytest.raises`,
  `patch`).
- [3_oop](../3_oop/) - классы и методы: моки подменяют объекты и их
  методы.
- [6_standard_library](../6_standard_library/) - `pathlib` и `datetime`
  встречаются в упражнениях.
- Виртуальное окружение и `pip` -
  [other/01_environments_and_packaging](
  ../../other/01_environments_and_packaging/README.md):
  pytest не входит в стандартную библиотеку, его нужно установить.

## Структура раздела

- **[01_theory/](./01_theory/)** - теория:
  - [01_pytest_basics_and_structure.md](
    ./01_theory/01_pytest_basics_and_structure.md) -
    что такое автотест, установка pytest, правила обнаружения тестов.
  - [02_fixtures.md](./01_theory/02_fixtures.md) - подготовка и очистка
    состояния для тестов.
  - [03_parametrize.md](./01_theory/03_parametrize.md) - один тест на много
    наборов входных данных.
  - [04_mocking_unittest_mock_monkeypatch.md](
    ./01_theory/04_mocking_unittest_mock_monkeypatch.md) -
    изоляция от внешнего мира через `unittest.mock` и `monkeypatch`.
  - [05_markers_and_config.md](./01_theory/05_markers_and_config.md) -
    маркеры (`skip`, `xfail`, свои) и конфигурация pytest.
  - [06_coverage.md](./01_theory/06_coverage.md) - line vs branch
    coverage и как читать отчёт.
  - [07_unittest_vs_pytest.md](./01_theory/07_unittest_vs_pytest.md) -
    для понимания легаси-кода на `unittest`.
- **[02_examples/](./02_examples/)** - 7 runnable-примеров:
  - [01_pytest_basic_tests](
    ./02_examples/01_pytest_basic_tests/test_calculator.py) -
    базовые проверки и правила обнаружения тестов.
  - [02_fixtures_demo](./02_examples/02_fixtures_demo/test_account.py) -
    фикстуры для подготовки данных и очистки ресурсов.
  - [03_parametrize_demo](
    ./02_examples/03_parametrize_demo/test_validators.py) -
    параметризация тестов декоратором `parametrize`.
  - [04_mock_and_monkeypatch_demo](
    ./02_examples/04_mock_and_monkeypatch_demo/test_notifier.py) -
    подмена сетевых зависимостей через `Mock` и `monkeypatch`.
  - [05_markers_demo](./02_examples/05_markers_demo/test_markers.py) -
    маркеры пропуска, ожидаемых падений и кастомные метки.
  - [06_coverage_demo](./02_examples/06_coverage_demo/test_discount.py) -
    замер покрытия строк и ветвлений с отчётом `pytest-cov`.
  - [07_unittest_vs_pytest_demo](
    ./02_examples/07_unittest_vs_pytest_demo/test_stack_pytest.py) -
    сравнение стилей `unittest.TestCase` и функций `pytest`.
- **[03_exercises/](./03_exercises/)** - 6 упражнений:
  - [01_write_unit_tests_for_calculator](
    ./03_exercises/01_write_unit_tests_for_calculator/test_calculator.py) -
    написание unit-тестов для калькулятора и проверка исключений.
  - [02_fixtures_for_temp_files](
    ./03_exercises/02_fixtures_for_temp_files/test_file_storage.py) -
    фикстура с yield для создания и очистки временных файлов.
  - [03_parametrize_validation_rules](
    ./03_exercises/03_parametrize_validation_rules/test_password_rules.py) -
    параметризованные проверки правил валидации паролей.
  - [04_mock_external_api_call](
    ./03_exercises/04_mock_external_api_call/test_payment_client.py) -
    мокирование вызова платёжного шлюза через `unittest.mock`.
  - [05_monkeypatch_env_and_time](
    ./03_exercises/05_monkeypatch_env_and_time/test_config.py) -
    подмена переменных окружения и времени с `monkeypatch`.
  - [06_custom_markers_slow_tests](
    ./03_exercises/06_custom_markers_slow_tests/test_report.py) -
    настройка кастомного маркера `slow` и условного пропуска.
- **[04_exercises_answers/](./04_exercises_answers/)** - готовые решения.

## Как проходить

1. `01_pytest_basics_and_structure` -> `02_fixtures` -> `03_parametrize` -
   базовая механика pytest.
2. `04_mocking...` - как изолировать тест от внешнего мира.
3. `05_markers_and_config`, `06_coverage` - организация большого набора
   тестов и метрика покрытия.
4. `07_unittest_vs_pytest` - для понимания легаси-кода на `unittest`.

## Запуск

pytest и pytest-cov - сторонние пакеты. Ставьте их в виртуальное окружение,
а не в системный Python: как создать и активировать venv, описано в
[other/01_environments_and_packaging](
../../other/01_environments_and_packaging/README.md).

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install pytest pytest-cov

pytest 02_examples/01_pytest_basic_tests -v
pytest 03_exercises/01_write_unit_tests_for_calculator -v

# покрытие (требует pytest-cov):
pytest 02_examples/06_coverage_demo --cov=discount --cov-report=term-missing
```

## Когда двигаться дальше

Когда можете написать тест с fixture и `parametrize`, проверить
исключение через `pytest.raises`, подменить внешний вызов через
`unittest.mock.patch` или `monkeypatch` и прочитать отчёт покрытия -
переходите к [8_algorithms_dsa](../8_algorithms_dsa/). Навык писать тесты
пригодится во всех следующих разделах.

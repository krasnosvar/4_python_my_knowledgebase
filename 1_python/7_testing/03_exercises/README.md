# Упражнения: testing

Каждое упражнение содержит готовый исходный модуль и файл теста с `TODO`
внутри тестовых функций: задача написать содержимое теста (assert'ы,
моки, параметризацию), а не имплементацию исходного кода.

Запуск задания: `pytest 03_exercises/01_write_unit_tests_for_calculator`

Ответы: `pytest 04_exercises_answers/01_write_unit_tests_for_calculator`

## Список упражнений

1. [01_write_unit_tests_for_calculator](
   01_write_unit_tests_for_calculator/test_calculator.py) -
   базовые unit-тесты и `pytest.raises`.
2. [02_fixtures_for_temp_files](
   02_fixtures_for_temp_files/test_file_storage.py) -
   fixture с yield-teardown для временных файлов.
3. [03_parametrize_validation_rules](
   03_parametrize_validation_rules/test_password_rules.py) -
   parametrize для валидатора паролей.
4. [04_mock_external_api_call](
   04_mock_external_api_call/test_payment_client.py) -
   patch внешнего HTTP-вызова.
5. [05_monkeypatch_env_and_time](
   05_monkeypatch_env_and_time/test_config.py) -
   monkeypatch переменных окружения и времени.
6. [06_custom_markers_slow_tests](
   06_custom_markers_slow_tests/test_report.py) -
   кастомные маркеры и условный skip.

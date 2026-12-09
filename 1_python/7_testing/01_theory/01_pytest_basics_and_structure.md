# pytest: основы и структура тестов

## Что такое автотест и зачем он нужен

**Автотест** - небольшая функция, которая вызывает ваш код с известными
входными данными и проверяет, что результат именно такой, какой ожидается.
Вместо того чтобы после каждой правки вручную запускать программу и
глазами сверять вывод, вы один раз описываете проверки, и дальше одна
команда за секунды прогоняет их все.

Зачем это нужно:

- **Защита от регрессий**: правка в одном месте незаметно ломает другое;
  тесты ловят это сразу, а не у пользователя.
- **Смелость менять код**: рефакторинг без тестов - это надежда, с
  тестами - проверяемый факт.
- **Документация поведения**: тест показывает на примере, как функцию
  вызывать и что она должна вернуть.

Внутри тестов используется уже знакомый `assert условие`: если условие
ложно, Python выбрасывает исключение `AssertionError`, и тест считается
упавшим.

## pytest

pytest - де-факто стандарт тестирования в Python: минимум boilerplate
(служебного кода, который приходится писать «для порядка»), обычные
`assert` без специальных методов, богатая экосистема плагинов.

pytest - сторонняя библиотека, её нужно установить (лучше внутри
виртуального окружения, см.
[01_environments_and_packaging](
../../../other/01_environments_and_packaging/README.md)):

```bash
pip install pytest
```

## Минимальный тест

```python
# test_calculator.py
def add(a: int, b: int) -> int:
    return a + b

def test_add_positive_numbers():
    assert add(2, 3) == 5

def test_add_negative_numbers():
    assert add(-1, -1) == -2
```

Запуск: `pytest` (или `pytest test_calculator.py`, `pytest -k add_positive`).
Никакого наследования от `TestCase`, никакого `self.assertEqual` - простой
`assert`. pytest переписывает `assert` во время сбора тестов, чтобы при
падении показать подробный diff (значения переменных, а не просто
«AssertionError»).

## Правила обнаружения тестов

pytest ищет тесты по соглашению об именовании, без явной регистрации:

- файлы: `test_*.py` или `*_test.py`;
- функции: `test_*` внутри этих файлов;
- классы: `Test*` (без `__init__`), методы внутри - `test_*`.

```
tests/
  test_calculator.py
  test_user_service.py
  conftest.py          # общие fixtures для всей директории
```

## Структура теста: Arrange-Act-Assert

```python
def test_withdraw_reduces_balance():
    # Arrange: подготовка данных
    account = Account(balance=100)

    # Act: вызов тестируемого поведения
    account.withdraw(30)

    # Assert: проверка результата
    assert account.balance == 70
```

Явное разделение на три части (даже без комментариев) - стандарт
читаемости: тест должен быть понятен без необходимости запускать его в
отладчике.

## Проверка исключений

```python
import pytest

def test_withdraw_raises_on_insufficient_funds():
    account = Account(balance=10)
    with pytest.raises(ValueError, match="insufficient funds"):
        account.withdraw(100)
```

`pytest.raises` - контекстный менеджер, который проверяет, что внутри
блока действительно бросается указанное исключение (и опционально что
сообщение соответствует regex через `match`). Тест **упадёт**, если
исключение не будет брошено: это отличает `pytest.raises` от простого
`try/except` с игнорированием.

## Полезные флаги запуска

```bash
pytest                      # запустить все тесты
pytest -v                   # подробный вывод (имя каждого теста)
pytest -x                   # остановиться на первом упавшем тесте
pytest -k "withdraw"        # запустить только тесты, где "withdraw" в имени
pytest --lf                 # запустить только тесты, упавшие в прошлый раз
pytest tests/test_account.py::test_withdraw_reduces_balance  # один тест
```

## Организация проекта

```
myapp/
  __init__.py
  account.py
tests/
  conftest.py
  test_account.py
pytest.ini   (или pyproject.toml с секцией [tool.pytest.ini_options])
```

`pytest.ini`/`pyproject.toml` задают конфигурацию: пути поиска тестов,
маркеры, опции по умолчанию, чтобы не передавать их каждый раз в CLI.

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-ra -q"
```

## Проверить понимание

1. Чем проверка выброса ошибки через `with pytest.raises(ValueError):`
   лучше конструкции `try ... except ValueError: pass`?
2. По каким правилам pytest автоматически находит тестовые файлы и функции
   в проекте без явной конфигурации?

<details>
<summary>Разбор</summary>

1. Если функция перестанет выбрасывать исключение, блок `try/except: pass`
   молча завершится успехом, и регрессия останется незамеченной. Менеджер
   `pytest.raises` в таком случае принудительно уронит тест с ошибкой
   `Failed: DID NOT RAISE <class 'ValueError'>`.
2. pytest рекурсивно ищет файлы с именами `test_*.py` или `*_test.py`, а
   внутри них запускает функции с префиксом `test_*` и методы `test_*`
   внутри классов с префиксом `Test*` (без метода `__init__`).

</details>

Дальше: [02_fixtures.md](02_fixtures.md).

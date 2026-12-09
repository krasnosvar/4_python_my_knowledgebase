# unittest vs pytest

Фреймворк `unittest` входит в стандартную библиотеку Python (наследуя
архитектуру JUnit), тогда как `pytest` является сторонним пакетом, ставшим
общепринятым стандартом отрасли. Знакомство с `unittest` полезно для работы
с легаси-проектами, причём pytest умеет выполнять тесты `unittest` без
дополнительных изменений.

## unittest: пример

```python
import unittest

class TestAccount(unittest.TestCase):
    def setUp(self):
        self.account = Account(balance=100)

    def tearDown(self):
        self.account.close()

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70)

    def test_withdraw_raises_on_overdraft(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(1000)

if __name__ == "__main__":
    unittest.main()
```

## Тот же тест на pytest

```python
import pytest

@pytest.fixture
def account():
    acc = Account(balance=100)
    yield acc
    acc.close()

def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 70

def test_withdraw_raises_on_overdraft(account):
    with pytest.raises(ValueError):
        account.withdraw(1000)
```

## Ключевые отличия

| Критерий | `unittest` | `pytest` |
|---|---|---|
| Проверки | `self.assertEqual` и др. | Обычный оператор `assert` |
| Жизненный цикл | Методы `setUp`/`tearDown` | Модульные и гибкие fixtures |
| Параметры | Требует `subTest` или библиотек | `@pytest.mark.parametrize` |
| Структура | Обязательные классы `TestCase` | Простые функции или классы |
| Экосистема | Базовая стандартная | Богатый набор внешних плагинов |
| Сбор тестов | Явный вызов или `TestLoader` | Автоматический по именам |

## subTest в unittest: частичный аналог parametrize

```python
class TestAdd(unittest.TestCase):
    def test_add_various(self):
        cases = [(2, 3, 5), (-1, 1, 0), (0, 0, 0)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(add(a, b), expected)
```

Конструкция `subTest` изолирует проверки внутри цикла, но в отчёте они
фигурируют в рамках единого теста, уступая в прозрачности `parametrize`.

## Совместимость: запуск тестов unittest через pytest

```bash
pytest tests/  # автоматически соберёт и классы TestCase, и функции test_*
```

Это позволяет проводить постепенную миграцию кодовой базы: старые классы
сохраняются без правок, а новые функции пишутся сразу в идиоматичном стиле
pytest.

## Когда предпочесть unittest

- Требование работы исключительно на стандартной библиотеке без внешних
  зависимостей.
- Устоявшийся корпоративный репозиторий, где затраты на миграцию не
  оправданы.

Для новых разработок в современной экосистеме Python стандартом является
`pytest`.

## Проверить понимание

1. Почему в тестах на pytest не требуется использовать специальные методы
   наподобие `self.assertEqual(a, b)`?
2. Можно ли запустить существующий тестовый набор на базе `unittest.TestCase`
   с помощью команды `pytest`?

<details>
<summary>Разбор</summary>

1. pytest на этапе сбора тестов выполняет интроспекцию и переписывание
   байткода оператора `assert`. При падении `assert a == b` pytest сам
   генерирует подробный diff со значениями переменных без необходимости в
   специализированных вспомогательных методах.
2. Да, pytest полностью поддерживает выполнение тестов, написанных на
   `unittest.TestCase`, что позволяет запускать их без каких-либо правок и
   постепенно рефакторить проект.

</details>

Дальше: переходите к примерам в [02_examples](../02_examples/) и
упражнениям в [03_exercises](../03_exercises/README.md).

# Параметризация тестов

Декоратор `@pytest.mark.parametrize` запускает один тест на целом наборе
входных данных вместо копирования тела функции под каждый отдельный случай.

## Базовый синтаксис

```python
import pytest

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
])
def test_add(a, b, expected):
    assert add(a, b) == expected
```

pytest запустит функцию три раза, подставляя каждую строку кортежа как
`a`, `b`, `expected`. В выводе каждый запуск виден отдельно
(`test_add[2-3-5]`, `test_add[-1-1-0]`). Падение одного набора данных не
маскирует остальные проверки.

## Именование тестовых случаев (ids)

```python
@pytest.mark.parametrize("value, expected", [
    (0, False),
    (1, True),
    (-5, True),
], ids=["zero", "positive", "negative"])
def test_is_truthy(value, expected):
    assert bool(value) == expected
```

Без `ids` pytest генерирует идентификатор по значениям параметров. Для
сложных объектов он может быть нечитаемым (`test_x[obj0]`).
Явные `ids` делают вывод `pytest -v` понятным без заглядывания в код теста.

## Ожидаемые исключения через parametrize

```python
@pytest.mark.parametrize("amount, expected_exception", [
    (-10, ValueError),
    (10_000, InsufficientFundsError),
])
def test_withdraw_errors(account, amount, expected_exception):
    with pytest.raises(expected_exception):
        account.withdraw(amount)
```

## Комбинация нескольких parametrize (декартово произведение)

```python
@pytest.mark.parametrize("currency", ["USD", "EUR"])
@pytest.mark.parametrize("amount", [10, 100])
def test_convert(amount, currency):
    ...  # запустится 4 раза: все комбинации amount x currency
```

Несколько декораторов `parametrize` над одной функцией перемножаются: это
удобно для матрицы независимых параметров. При большом числе комбинаций
тестов становится слишком много, и лучше явно задавать список кортежей.

## Параметризация fixture

```python
@pytest.fixture(params=["sqlite", "postgres"])
def db_backend(request):
    return create_backend(request.param)

def test_query_works_on_all_backends(db_backend):
    assert db_backend.query("SELECT 1") == 1
```

В отличие от `parametrize` над тестом, параметризованная fixture
переиспользуется во **всех** тестах, которые её запрашивают: каждый такой
тест автоматически прогоняется для каждого значения из `params`.

## Когда использовать

- Одинаковая логика теста с разными входными данными: `parametrize` вместо
  копирования нескольких однотипных тестовых функций.
- Разные конфигурации или бэкенды, обязанные проходить единый набор
  тестов: параметризованная fixture.
- Если тестовые случаи требуют принципиально разной логики подготовки или
  проверок, разделяйте их на отдельные тесты.

## Проверить понимание

1. Что произойдёт при падении одного из параметров в тесте, задекорированном
   `@pytest.mark.parametrize`: прервутся ли остальные проверки этого теста?
2. Зачем параметру декоратора передавать список `ids`?

<details>
<summary>Разбор</summary>

1. pytest регистрирует каждую комбинацию параметров как независимый тест.
   Падение одного кортежа данных отметится в отчёте как `FAILED`, но pytest
   продолжит выполнение всех остальных параметров того же теста.
2. Аргумент `ids` задаёт понятные человекочитаемые имена для каждого набора
   параметров, отображаемые в консоли и отчётах CI вместо строковых
   представлений самих объектов.

</details>

Дальше:
[04_mocking_unittest_mock_monkeypatch.md](
04_mocking_unittest_mock_monkeypatch.md).

# Маркеры и конфигурация pytest

## Встроенные маркеры

```python
import sys
import pytest

@pytest.mark.skip(reason="функция ещё не реализована")
def test_future_feature():
    ...

@pytest.mark.skipif(sys.platform == "win32", reason="не работает на Windows")
def test_unix_only():
    ...

@pytest.mark.xfail(reason="известный баг, тикет JIRA-123")
def test_known_bug():
    assert buggy_function() == 42  # падение не ломает весь прогон

@pytest.mark.slow
def test_heavy_integration():
    ...
```

- `skip`/`skipif`: тест исключается из запуска.
- `xfail`: тест выполняется, но ожидаемое падение фиксируется как `XFAIL`
  без остановки пайплайна. Если же тест неожиданно пройдёт, он отметится
  как `XPASS` (с параметром `strict=True` такой исход станет ошибкой).
- Пользовательские маркеры (`slow`, `integration`, `smoke`): группируют
  тесты для выборочного прогона.

## Регистрация пользовательских маркеров

pytest предупреждает о неизвестных маркерах, если они не зарегистрированы
в конфигурационном файле:

```toml
# pyproject.toml
[tool.pytest.ini_options]
markers = [
    "slow: помечает медленные тесты",
    "integration: тесты, требующие внешних сервисов",
]
```

## Запуск по маркерам

```bash
pytest -m "not slow"              # пропустить медленные тесты
pytest -m "integration"           # только интеграционные
pytest -m "slow or integration"   # логические выражения над маркерами
```

Типичный сценарий для CI: быстрый запуск легковесных unit-тестов
(`pytest -m "not slow"`) на каждый коммит и полный прогон перед релизом.

## conftest.py и хуки

Файл `conftest.py` служит не только для фикстур, но и для хуков pytest,
управляющих сбором и фильтрацией тестов:

```python
# conftest.py
def pytest_collection_modifyitems(config, items):
    for item in items:
        if "slow" in item.keywords and not config.getoption("--run-slow"):
            item.add_marker(pytest.mark.skip(reason="нужен флаг --run-slow"))
```

## pytest.ini и pyproject.toml

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-ra --strict-markers -q"
markers = ["slow: медленные тесты"]
```

- `testpaths`: директории поиска тестов по умолчанию.
- `addopts`: базовые опции запуска CLI.
- `--strict-markers`: превращает использование незарегистрированных
  маркеров в критическую ошибку, исключая опечатки.

## Плагины

Популярные плагины экосистемы: `pytest-cov` (замер покрытия),
`pytest-asyncio` (тестирование асинхронного кода), `pytest-mock` (фикстура
`mocker`), `pytest-xdist` (многопроцессный параллельный запуск).
Плагины подключаются автоматически через entry points после установки через
`pip`.

## Проверить понимание

1. Чем отличается поведение маркеров `@pytest.mark.skip` и
   `@pytest.mark.xfail`?
2. Зачем в конфигурационном файле pytest рекомендуется указывать флаг
   `--strict-markers`?

<details>
<summary>Разбор</summary>

1. Маркер `skip` полностью предотвращает выполнение тела тестовой функции.
   Маркер `xfail` запускает тест: если он падает с ошибкой, pytest отмечает
   его как ожидаемое падение (`XFAIL`), не ломая весь прогон; если проходит,
   отмечает как `XPASS`.
2. Флаг `--strict-markers` запрещает использование маркеров, не описанных
   в секции `markers` конфигурации. Это защищает от опечаток в декораторах
   (например, `@pytest.mark.solw`), из-за которых тест мог бы случайно
   запуститься в неподходящем сценарии.

</details>

Дальше: [06_coverage.md](06_coverage.md).

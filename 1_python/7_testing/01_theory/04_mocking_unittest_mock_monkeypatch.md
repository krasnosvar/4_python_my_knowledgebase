# Моки: unittest.mock и monkeypatch

## Зачем нужны моки

Замена реальной зависимости (сеть, база данных, системные часы, внешний API)
на управляемую подделку делает тест быстрым, стабильным и независимым от
окружения.

## Mock и MagicMock

```python
from unittest.mock import Mock, MagicMock

mock_repo = Mock()
mock_repo.get_user.return_value = {"id": 1, "name": "den"}

result = mock_repo.get_user(1)
assert result == {"id": 1, "name": "den"}
mock_repo.get_user.assert_called_once_with(1)
```

- Любой атрибут или метод на `Mock` создаётся на лету и сам является `Mock`.
- `MagicMock` дополнительно реализует протоколы и магические методы
  (`__len__`, `__iter__`, `__enter__`). Он нужен, если объект используется
  как контекстный менеджер или итератор.
- Проверочные методы `assert_called_once_with(...)`, `assert_not_called()`,
  `call_count` валидируют то, как именно вызывался мок.

## side_effect: динамическое поведение

```python
mock_repo.get_user.side_effect = [
    {"id": 1, "name": "den"},
    ConnectionError("timeout"),
]

mock_repo.get_user(1)  # первый вызов -> словарь
mock_repo.get_user(2)  # второй вызов -> исключение ConnectionError
```

`side_effect` в виде списка возвращает разные результаты на каждый
последующий вызов; в виде функции вычисляет результат динамически от переданных
аргументов; в виде класса исключения выбрасывает ошибку.

## patch: подмена зависимости на время теста

```python
from unittest.mock import patch

def test_send_notification():
    with patch("myapp.services.notifier.requests.post") as mock_post:
        mock_post.return_value.status_code = 200
        send_notification("hello")
        mock_post.assert_called_once()
```

Главное правило: **патчить нужно там, где объект используется, а не там, где
он объявлен**. Если модуль `myapp/services/notifier.py` импортирует
`requests` и вызывает `requests.post`, патчить нужно
`"myapp.services.notifier.requests.post"`, а не `"requests.post"`. Иначе
подмена не затронет уже связанную ссылку внутри целевого модуля.

```python
@patch("myapp.services.notifier.requests.post")
def test_send_notification(mock_post):
    mock_post.return_value.status_code = 200
    send_notification("hello")
```

При нескольких декораторах `@patch` моки передаются в параметры теста
в обратном порядке (снизу вверх).

## monkeypatch: встроенная fixture pytest

```python
def test_uses_env_var(monkeypatch):
    monkeypatch.setenv("API_KEY", "test-key")
    assert get_api_key() == "test-key"

def test_uses_current_time(monkeypatch):
    monkeypatch.setattr("myapp.utils.time.time", lambda: 1_700_000_000.0)
    assert get_timestamp() == 1_700_000_000.0
```

Fixture `monkeypatch` предоставляет методы `setattr`, `delattr`, `setenv`,
`delenv`, `syspath_prepend`. Её главное достоинство - **гарантированный
автоматический откат** изменений после завершения теста без необходимости
писать контекстные блоки.

## patch vs monkeypatch

| Критерий | `unittest.mock.patch` | `monkeypatch` (pytest) |
|---|---|---|
| Откат | Нужен `with` или декоратор | Автоматически через fixture teardown |
| Возможности | Mock с проверкой вызовов | Подмена атрибутов, env, путей |
| Интеграция | Стандартная библиотека Python | Встроенный инструмент pytest |

Часто их объединяют: `monkeypatch.setattr` используют для безопасной
подмены ссылки, передавая объект `Mock()` в качестве нового значения.

## Частые ошибки

- Патчинг объекта в модуле определения вместо модуля использования.
- Чрезмерное мокирование: если тест изолирует почти все зависимости, он
  проверяет лишь реализацию моков, а не работу компонентов системы.
- Пропуск проверок аргументов: если важен факт обращения к сервису,
  обязательно вызывайте `assert_called_with(...)`.

## Проверить понимание

1. Почему выражение `patch("requests.get")` может не сработать, если в
   тестируемом модуле `service.py` написан импорт `from requests import get`?
2. В чём преимущество встроенной фикстуры `monkeypatch` перед ручной
   модификацией `os.environ["VAR"] = "val"` в теле теста?

<details>
<summary>Разбор</summary>

1. При инструкции `from requests import get` модуль `service` связывает имя
   `get` в своём локальном пространстве имён со ссылкой на функцию. Патч
   `requests.get` изменит атрибут в самом модуле `requests`, но в `service`
   останется старая прямая ссылка. Патчить нужно `"service.get"`.
2. Прямая модификация `os.environ` сохраняется и после завершения теста,
   загрязняя окружение для последующих тестов. Фикстура `monkeypatch`
   автоматически восстанавливает исходные значения переменных окружения
   сразу после завершения теста.

</details>

Дальше: [05_markers_and_config.md](05_markers_and_config.md).

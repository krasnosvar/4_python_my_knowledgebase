# Fixtures

Fixture - переиспользуемая функция подготовки и очистки состояния для тестов,
объявленная через `@pytest.fixture`. Заменяет `setUp`/`tearDown` из
`unittest` более гибким и композируемым механизмом.

## Базовое использование

```python
import pytest

@pytest.fixture
def account():
    return Account(balance=100)

def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 70

def test_deposit(account):
    account.deposit(50)
    assert account.balance == 150
```

Имя параметра теста должно совпадать с именем fixture: pytest сам находит
и вызывает нужную функцию и передаёт её результат в тест. Такой подход
называется **dependency injection** (внедрение зависимостей): функция не
создаёт нужные ей объекты сама, а получает их готовыми снаружи от pytest.
Тест не заботится о создании `account` и не требует явного импорта fixture.

## Setup и teardown через yield

```python
@pytest.fixture
def temp_database():
    db = create_test_database()  # setup
    yield db                      # значение, которое получает тест
    db.close()                    # teardown: выполнится всегда после теста
```

Код после `yield` выполняется гарантированно после теста, независимо от того,
прошёл он или упал.

## Области видимости (scope)

```python
@pytest.fixture(scope="function")  # по умолчанию: новый объект на тест
def account(): ...

@pytest.fixture(scope="module")    # один объект на все тесты файла
def db_connection(): ...

@pytest.fixture(scope="session")   # один объект на весь прогон pytest
def docker_container(): ...
```

- `function` (по умолчанию) - самая надёжная изоляция: тесты не влияют
  друг на друга через разделяемое состояние.
- `module`/`session` - для тяжёлых ресурсов (поднятие БД или контейнера),
  но требует аккуратности: изменяемое состояние может нарушить
  независимость порядка запуска тестов.

## conftest.py: общие fixtures без импорта

Fixtures, объявленные в `conftest.py`, доступны всем тестам в той же
директории и её поддиректориях **без явного импорта**: pytest подключает их
автоматически:

```python
# tests/conftest.py
import pytest

@pytest.fixture
def api_client():
    return TestClient(app)
```

```python
# tests/test_users.py
def test_get_user(api_client):  # fixture доступна без импорта
    response = api_client.get("/users/1")
    assert response.status_code == 200
```

## Композиция fixtures

Fixture может зависеть от другой fixture: pytest сам строит граф
зависимостей и вызывает их в правильном порядке:

```python
@pytest.fixture
def db_connection():
    return connect_to_test_db()

@pytest.fixture
def user_repo(db_connection):
    return UserRepository(db_connection)

def test_find_user(user_repo):
    assert user_repo.find(1) is not None
```

## autouse: fixture без явного параметра

```python
@pytest.fixture(autouse=True)
def reset_global_state():
    yield
    global_cache.clear()
```

Применяется ко **всем** тестам в области видимости без явного указания
в аргументах функции. Полезно для сквозного сброса глобального состояния,
но злоупотребление делает скрытыми побочные эффекты.

## Фабрики через fixture

Когда тесту нужно несколько экземпляров с разными параметрами, fixture
возвращает функцию-фабрику, а не готовый объект:

```python
@pytest.fixture
def make_account():
    def _make(balance: int = 0) -> Account:
        return Account(balance=balance)
    return _make

def test_multiple_accounts(make_account):
    rich = make_account(balance=1000)
    poor = make_account(balance=0)
    assert rich.balance > poor.balance
```

## Проверить понимание

1. Чем поведение fixture с оператором `yield` отличается от обычной функции
   с `return`?
2. В чём опасность установки `scope="session"` или `scope="module"` для
   fixture, возвращающей изменяемый объект (например, список или словарь)?

<details>
<summary>Разбор</summary>

1. Инструкция `return` завершает выполнение функции навсегда. Конструкция
   `yield` приостанавливает выполнение fixture и передаёт управление тесту,
   а блок кода после `yield` гарантированно выполняется после завершения
   теста (даже при падении), обеспечивая этап teardown.
2. При общем scope один и тот же объект переиспользуется несколькими
   тестами. Если один тест мутирует этот объект, следующий тест получит уже
   изменённое состояние, что нарушит изоляцию и сделает результат прогона
   зависимым от порядка выполнения тестов.

</details>

Дальше: [03_parametrize.md](03_parametrize.md).

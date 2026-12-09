# logging: базовая настройка

## Почему не print

Команда `print` не поддерживает уровни важности, не может одновременно
писать в файл и системный журнал, не умеет автоматически прикреплять время,
имя модуля или номер строки, и не управляется централизованной конфигурацией
приложения. Модуль `logging` решает эти задачи через иерархию логгеров.

## Быстрый старт

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger(__name__)
logger.info("сервис запущен")
logger.warning("конфиг не найден, использую дефолт")
logger.error("не удалось подключиться к БД")
```

Идиома `logging.getLogger(__name__)` связывает имя логгера с модулем
(`myapp.services.user`), позволяя избирательно менять уровень детализации
логов для конкретного пакета без правок кода.

## Уровни важности

По возрастанию строгости: `DEBUG` < `INFO` < `WARNING` < `ERROR` <
`CRITICAL`. Вызов `logger.setLevel(logging.WARNING)` указывает логгеру
отсекать сообщения с меньшим приоритетом ещё до их форматирования и передачи
обработчикам.

```python
logger.debug("детали для отладки: %s", expensive_data)
```

Ленивое форматирование через `%s` с позиционными аргументами важно:
если уровень `DEBUG` выключен, строковая интерполяция и вызов `str()`
для объекта не выполняются. В случае f-строки (`f"...{expensive_data}"`)
вызов `str()` и сборка строки произойдут в любом случае ещё до вызова
метода.

## Обработчики (handlers) и форматировщики (formatters)

Логгер определяет, **что** логировать; handler - **куда** направить поток;
formatter - **как** оформить строку записи.

```python
import logging

logger = logging.getLogger("myapp")
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()  # вывод в stderr
console_handler.setLevel(logging.INFO)

file_handler = logging.FileHandler("app.log", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)

fmt = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
formatter = logging.Formatter(fmt)
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)
```

Один логгер может одновременно направлять записи в несколько мест: например,
в консоль выводятся события от `INFO` и выше, а в файл записываются все
детали, включая `DEBUG`.

## Иерархия логгеров и распространение (propagation)

```python
root_logger = logging.getLogger()  # корневой логгер (имя "")
app_logger = logging.getLogger("myapp")  # дочерний логгер
service_logger = logging.getLogger("myapp.service")  # вложенный логгер
```

По умолчанию события передаются по цепочке вверх родительским логгерам
(`propagate=True`). Если у `myapp.service` нет собственных обработчиков,
запись отправляется обработчикам `myapp`, а затем корневому логгеру.
`basicConfig()` настраивает корневой логгер, поэтому в библиотеках
обработчики не задают, позволяя приложению управлять логированием через
всплытие.

## Ротация логов: RotatingFileHandler

```python
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler(
    "app.log",
    maxBytes=10_000_000,
    backupCount=5,
    encoding="utf-8",
)
```

При достижении лимита `maxBytes` текущий файл переименовывается (`app.log.1`,
`app.log.2`), а логгер продолжает запись в новый `app.log`. Устаревшие архивы
свыше `backupCount` автоматически удаляются. Для ротации по календарным дням
используют `TimedRotatingFileHandler`.

## Частые ошибки

- Вызов `print` в коде библиотек: библиотеки должны лишь отправлять события
  в `logging.getLogger(__name__)` без собственных обработчиков.
- Повторный вызов `logging.basicConfig()`: в стандартном режиме он работает
  только один раз при первом обращении, если не указан флаг `force=True`.
- Логирование конфиденциальных данных (паролей, токенов, ПДн) на уровне `INFO`
  без маскирования.

## Проверить понимание

1. Почему для передачи параметров в логгер рекомендуется писать
   `logger.debug("Заказ: %s", order)` вместо f-строки
   `logger.debug(f"Заказ: {order}")`?
2. Что произойдёт с сообщением, отправленным в логгер `myapp.db`, если у
   этого логгера нет добавленных handler-ов, но у корневого логгера настроен
   `StreamHandler`?

<details>
<summary>Разбор</summary>

1. F-строка вычисляется сразу в месте вызова: Python выполняет `str(order)`
   и конкатенирует строку независимо от того, включен ли уровень `DEBUG`.
   При передаче аргумента через запятую `logging` отложит вызов `str()` и
   подстановку, а если уровень выключен, вовсе их пропустит.
2. Благодаря механизму propagation (`propagate=True` по умолчанию) событие
   поднимется по иерархии к логгеру `myapp`, а затем к корневому логгеру и
   будет выведено в консоль через `StreamHandler`.

</details>

Дальше: переходите к примерам в [02_examples](../02_examples/) и
упражнениям в [03_exercises](../03_exercises/README.md).

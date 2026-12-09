# datetime, time и часовые пояса

## time vs datetime

- `time` - работа с «системным» временем как числом секунд (`time.time()`,
  `time.monotonic()`, `time.perf_counter()`) и низкоуровневым `time.sleep`.
- `datetime` - работа с календарными датами и временем как со
  структурированными объектами: год, месяц, день, час, минута, арифметика
  между датами.

```python
import time

# unix-время (секунды с эпохи, может скакать при NTP-корректировке):
time.time()
# монотонные часы для измерения интервалов (не зависят от сдвигов часов):
time.monotonic()
# похож на monotonic, максимальная точность для бенчмарков:
time.perf_counter()
```

**Правило**: для измерения длительности («сколько прошло времени») всегда
используйте `time.monotonic()` или `time.perf_counter()`, но не `time.time()`.
Системные часы могут переводиться назад (NTP, ручная правка), из-за чего
разница `end - start` может стать отрицательной.

## Наивные и осведомлённые (aware) datetime

```python
from datetime import datetime, timezone

naive = datetime.now()              # без часового пояса - двусмысленно
aware = datetime.now(timezone.utc)  # с явным UTC - однозначно
```

- **Naive** datetime не знает, в каком часовом поясе он выражен: сравнение
  и арифметика между naive-датами из разных источников (сервер в UTC,
  клиент в MSK) приводит к ошибкам.
- **Aware** datetime хранит `tzinfo` - сравнения и конвертации корректны.
- Практика для бэкенда: хранить и передавать между сервисами только aware
  datetime в UTC, конвертировать в локальный часовой пояс только на границе
  отображения пользователю.

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo  # стандартная библиотека с Python 3.9+

utc_now = datetime.now(timezone.utc)
moscow_time = utc_now.astimezone(ZoneInfo("Europe/Moscow"))
print(moscow_time.isoformat())
```

Модуль `zoneinfo` (3.9+) стал стандартным способом работы с именованными
часовыми поясами. Он учитывает переходы на летнее время и исторические
изменения правил таймзон (в отличие от фиксированного смещения через
`timezone(timedelta(...))`).

## Разбор и форматирование

```python
from datetime import datetime

# строка -> datetime:
dt = datetime.strptime("2026-08-21 14:30", "%Y-%m-%d %H:%M")
# datetime -> строка:
s = dt.strftime("%d.%m.%Y %H:%M")

# ISO 8601, быстрее strptime:
dt2 = datetime.fromisoformat("2026-08-21T14:30:00+00:00")
```

`fromisoformat`/`isoformat` - предпочтительный способ работы с датами в
JSON, логах и API: однозначный формат, исключающий путаницу между днём и
месяцем (в отличие от форматов вроде `%d/%m/%Y` и `%m/%d/%Y`).

## Арифметика: timedelta

```python
from datetime import datetime, timedelta, timezone

now = datetime.now(timezone.utc)
in_a_week = now + timedelta(days=7)
diff = in_a_week - now  # timedelta(days=7)
print(diff.total_seconds())  # 604800.0
```

`timedelta` не понимает переменные интервалы («месяцы» и «годы», так как их
длительность непостоянна). Для календарных сдвигов вида «ровно через месяц»
используют сторонний `dateutil.relativedelta` или вычисляют новые компоненты
даты вручную.

## Частые ошибки

- Сравнение naive и aware datetime бросает `TypeError: can't compare
  offset-naive and offset-aware datetimes`.
- `datetime.utcnow()` (устарел с Python 3.12, deprecated) возвращает
  **naive** datetime со значением по шкале UTC - его легко ошибочно принять
  за aware UTC. Всегда используйте `datetime.now(timezone.utc)`.
- Хранение времени в БД без часового пояса и без строгого соглашения
  «всё в UTC» - частая причина багов при распределённой инфраструктуре.

## Проверить понимание

1. Почему для замера времени выполнения функции (`end - start`) нужно брать
   `time.monotonic()`, а не `time.time()`?
2. Что произойдёт при попытке выполнить `dt_naive < dt_aware` и как привести
   naive-объект к aware в UTC, если известно, что он сохранён по UTC?

<details>
<summary>Разбор</summary>

1. `time.time()` читает системные часы, которые могут скорректироваться
   демоном NTP или пользователем в любой момент (в том числе назад), что
   приведёт к искажению интервала или даже отрицательному значению.
   `time.monotonic()` гарантированно не убывает.
2. Будет выброшено исключение `TypeError` (нельзя сравнивать наивный и
   осведомлённый datetime). Чтобы сделать наивный datetime осведомлённым без
   сдвига времени, используют `dt_naive.replace(tzinfo=timezone.utc)`.

</details>

Дальше: [04_re_regular_expressions.md](04_re_regular_expressions.md).

# pathlib и os: работа с файловой системой

## pathlib: предпочтительный способ работы с путями

```python
from pathlib import Path

# Соединение путей через оператор / (кроссплатформенно):
p = Path("data") / "raw" / "file.csv"
print(p)  # data/raw/file.csv (или data\raw\file.csv на Windows)

p.exists()  # существует ли путь
p.is_file()
p.is_dir()
p.parent  # data/raw
p.name  # file.csv
p.stem  # file (без расширения)
p.suffix  # .csv
p.with_suffix(".json")  # data/raw/file.json

# Создать все недостающие родительские директории:
p.parent.mkdir(parents=True, exist_ok=True)
```

`pathlib.Path` - объектный API поверх путей в файловой системе. Он заменяет
ручную конкатенацию строк (`os.path.join`) и большинство функций `os.path`.
Оператор `/` работает независимо от ОС (сам выбирает разделитель `/` или
`\`), исключая ошибки вида `"data" + "/" + "raw"`.

## Чтение и запись файлов через Path

```python
text = Path("config.txt").read_text(encoding="utf-8")
Path("output.txt").write_text("result", encoding="utf-8")

data = Path("data.bin").read_bytes()
Path("data.bin").write_bytes(data)
```

Методы `read_text` и `write_text` лаконичнее вызова `open(...)`/`with` для
простых задач полного чтения или записи небольшого файла. Для построчной
обработки больших файлов используют потоковое чтение:
`with path.open(encoding="utf-8") as f: for line in f`.

## Обход директорий

```python
# Только непосредственные элементы директории:
for path in Path("logs").iterdir():
    print(path)

# Поиск по маске без рекурсии:
for path in Path("logs").glob("*.log"):
    print(path)

# Рекурсивный поиск, включая все поддиректории:
for path in Path("logs").rglob("*.log"):
    print(path)
```

Метод `rglob("*.log")` эквивалентен `glob("**/*.log", recursive=True)` из
модуля `glob` и решает задачу поиска файлов по шаблону в одну строку.

## os и os.path: когда всё ещё нужны

Модуль `pathlib` не заменяет модуль `os` целиком:

```python
import os

os.environ["MY_VAR"]  # переменные окружения
os.getenv("MY_VAR", "default")
os.cpu_count()  # число ядер CPU
os.getpid()  # PID текущего процесса

# Рекурсивный обход с управлением списком директорий:
for root, dirs, files in os.walk("logs"):
    for name in files:
        print(os.path.join(root, name))
```

Функция `os.walk` полезна, когда нужно отфильтровать поддиректории на лету:
модификация списка `dirs` прямо в теле цикла позволяет не заходить в
ненужные папки (например, `.git` или `node_modules`).

## Временные файлы и директории

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    tmp_path = Path(tmp)
    (tmp_path / "scratch.txt").write_text("data", encoding="utf-8")
    # Директория и её файлы удаляются автоматически при выходе из with
```

Конструкции `tempfile.TemporaryDirectory` и `NamedTemporaryFile` -
стандартный способ изоляции файловых операций в тестах без необходимости
ручной очистки после выполнения.

## Частые ошибки

- Конкатенация путей строками (`base + "/" + name`) вместо `Path`: ломается
  на Windows и приводит к дублированию или потере слэшей.
- Отсутствие аргумента `encoding="utf-8"`: на разных операционных системах
  дефолтная кодировка отличается, что приводит к `UnicodeDecodeError` при
  переносе кода.
- Сравнение путей как простых строк (`str(p1) == str(p2)`) вместо объектов
  `Path`: метод `resolve()` нормализует пути с учётом относительных ссылок
  и регистра файловой системы.

## Проверить понимание

1. Чем отличается поведение метода `Path.glob("*.log")` от
   `Path.rglob("*.log")`?
2. В какой ситуации функция `os.walk()` удобнее использования
   `Path.rglob()`?

<details>
<summary>Разбор</summary>

1. `Path.glob("*.log")` ищет файлы только на верхнем уровне указанной
   папки, а `Path.rglob("*.log")` выполняет рекурсивный поиск по всему
   дереву вложенных поддиректорий.
2. `os.walk()` на каждом шаге даёт доступ к списку папок `dirs`. Изменяя
   `dirs[:]` на месте, можно исключить целые ветки дерева каталогов (к
   примеру, `.git` или `venv`) из дальнейшего сканирования.

</details>

Дальше: [07_logging_basics.md](07_logging_basics.md).

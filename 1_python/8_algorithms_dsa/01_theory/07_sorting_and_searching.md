# Сортировка и поиск

## Встроенная сортировка: Timsort

Функции `list.sort()` и `sorted()` в CPython используют Timsort - гибрид
merge sort и insertion sort, оптимизированный под реальные данные:

- Гарантированная сложность **O(n log n)** в худшем случае.
- **O(n)** на уже отсортированных или частично отсортированных данных.
- **Стабильная** сортировка: элементы с равными ключами сохраняют
  взаимный порядок. Это важно при многоступенчатой сортировке (сначала по
  одному полю, затем по другому).

```python
data = [
    {"name": "b", "age": 30},
    {"name": "a", "age": 30},
    {"name": "c", "age": 25},
]

by_age = sorted(data, key=lambda d: d["age"])
# Стабильная сортировка по имени сохранит относительный порядок
# записей с одинаковым возрастом:
by_age_then_name = sorted(by_age, key=lambda d: d["name"])
```

Практическое правило: **в реальном коде всегда используйте**
`sorted()` или `.sort()`.
Встроенная сортировка реализована на языке C и работает быстрее любой
рукописной функции на Python.

## Быстрая сортировка (quicksort): идея

Стратегия «разделяй и властвуй»: выбираем опорный элемент (pivot),
разбиваем массив на элементы меньше и больше pivot, рекурсивно
(см. [05_recursion_basics.md](./05_recursion_basics.md)) сортируем части.

```python
def quicksort(items: list[int]) -> list[int]:
    if len(items) <= 1:
        return items
    pivot = items[len(items) // 2]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quicksort(less) + equal + quicksort(greater)
```

Сложность: в среднем O(n log n), в худшем случае O(n²) (например, при
неудачном выборе pivot на уже упорядоченном массиве).

## Сортировка слиянием (merge sort): идея

Гарантированная сложность O(n log n) ценой O(n) дополнительной памяти:

```python
def merge_sort(items: list[int]) -> list[int]:
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)

def _merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
```

## Бинарный поиск

Требует **отсортированного** массива, обеспечивая O(log n) вместо O(n):

```python
def binary_search(items: list[int], target: int) -> int:
    left, right = 0, len(items) - 1
    while left <= right:
        mid = (left + right) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

В стандартной библиотеке Python есть готовый модуль `bisect`:

```python
import bisect

items = [1, 3, 5, 7, 9]
index = bisect.bisect_left(items, 5)  # позиция элемента 5
exists = index < len(items) and items[index] == 5
```

Функции `bisect.bisect_left`/`bisect_right` и `bisect.insort` поддерживают
массив отсортированным при вставке новых элементов.

## Бинарный поиск по предикату

Бинарный поиск можно применять к любому монотонному предикату
(False...False True...True):

```python
def find_first_true(predicate, low: int, high: int) -> int:
    while low < high:
        mid = (low + high) // 2
        if predicate(mid):
            high = mid
        else:
            low = mid + 1
    return low
```

## Сравнение сложностей поиска

| Метод | Требование | Сложность |
|---|---|---|
| Линейный поиск (`in`, цикл) | нет | O(n) |
| Бинарный поиск | отсортированный вход | O(log n) |
| Поиск в `dict`/`set` | хешируемый ключ | O(1) в среднем |

## Проверить понимание

1. Что означает свойство стабильности Timsort и почему при вызове
   `sorted(by_age, key=lambda d: d["name"])` порядок записей с одинаковым
   именем останется упорядоченным по возрасту?
2. Почему бинарный поиск требует предварительной сортировки массива, и
   оправдана ли сортировка неотсортированного списка ради одного поиска?

<details>
<summary>Разбор</summary>

1. Стабильность означает, что элементы с равными ключами сортировки
   сохраняют свой первоначальный взаимный порядок. При сортировке по имени
   записи с одинаковым именем не меняются местами и сохраняют порядок,
   полученный на предыдущем шаге сортировки по возрасту.
2. Бинарный поиск отсекает половину пространства поиска на каждом шаге,
   полагаясь на транзитивность отношения порядка. Для одного разового поиска
   сортировать массив невыгодно: сортировка займёт O(n log n), что медленнее
   простого линейного поиска за O(n). Сортировка окупается только при
   множественных последующих запросах поиска.

</details>

Дальше: [08_dynamic_programming.md](08_dynamic_programming.md).

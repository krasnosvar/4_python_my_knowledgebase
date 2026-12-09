# Деревья и хеш-таблицы

Обходы и вставка в дерево ниже записаны рекурсивно. Если рекурсия ещё
непривычна, сначала прочитайте
[05_recursion_basics.md](./05_recursion_basics.md).

## Бинарное дерево: определение и обходы

**Бинарное дерево** - структура из узлов, где у каждого узла есть значение
и не больше двух потомков: левый и правый узел. Верхний узел называется
корнем, узлы без детей - листьями. Каждый ребёнок сам является корнем
меньшего дерева (поддерева): поэтому деревья естественно
обрабатывать рекурсией.

```python
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass
class TreeNode:
    value: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None
```

### Обходы в глубину (DFS): pre-order, in-order, post-order

```python
def preorder(node: TreeNode | None) -> list[int]:
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)

def inorder(node: TreeNode | None) -> list[int]:
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)

def postorder(node: TreeNode | None) -> list[int]:
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]
```

Для **бинарного дерева поиска (BST)** in-order обход всегда даёт значения
в отсортированном порядке: это ключевое свойство, на котором строятся
алгоритмы проверки BST и поиска k-го наименьшего элемента.

### Обход в ширину (BFS) по уровням

```python
from collections import deque

def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels
```

## Бинарное дерево поиска (BST): поиск, вставка

```python
def bst_search(node: TreeNode | None, target: int) -> bool:
    if node is None:
        return False
    if node.value == target:
        return True
    next_node = node.left if target < node.value else node.right
    return bst_search(next_node, target)

def bst_insert(node: TreeNode | None, value: int) -> TreeNode:
    if node is None:
        return TreeNode(value)
    if value < node.value:
        node.left = bst_insert(node.left, value)
    else:
        node.right = bst_insert(node.right, value)
    return node
```

Сложность поиска и вставки в BST составляет O(log n) для
**сбалансированного** дерева, но O(n) в худшем случае (когда дерево
выродилось в цепочку).

## heapq: двоичная куча (heap)

Куча гарантирует быстрый доступ только к **минимуму** (или максимуму),
а не полную сортировку.

```python
import heapq

nums = [5, 1, 8, 2, 9]
heapq.heapify(nums)  # O(n): превращает список в min-heap на месте
smallest = heapq.heappop(nums)  # O(log n): извлечь минимум
heapq.heappush(nums, 3)  # O(log n): добавить элемент
```

Модуль `heapq` в Python реализует только **min-heap**. Для max-heap
инвертируют знаки чисел (`[-x for x in nums]`):

```python
max_heap = [-x for x in nums]
heapq.heapify(max_heap)
largest = -heapq.heappop(max_heap)
```

### Типичное применение: top-K элементов

```python
import heapq
from collections import Counter

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    counts = Counter(nums)
    return heapq.nlargest(k, counts, key=counts.get)
```

Функции `heapq.nlargest`/`heapq.nsmallest` работают за O(n log k), что
эффективнее полной сортировки O(n log n), когда `k` заметно меньше `n`.

## Хеш-таблицы: dict и set

`dict` и `set` в CPython реализованы как хеш-таблицы: сложность O(1) в
среднем на вставку, поиск и удаление.

```python
def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}  # значение -> индекс
    for i, x in enumerate(nums):
        complement = target - x
        if complement in seen:  # O(1) в среднем
            return seen[complement], i
        seen[x] = i
    return None
```

Замена вложенного цикла (O(n²)) на проход с хеш-таблицей (O(n) времени,
O(n) памяти) - базовый компромисс между временем и памятью.

## Когда дерево, когда хеш-таблица

| Задача | Структура |
|---|---|
| Нужен порядок и диапазонные запросы | дерево / `bisect` над списком |
| Быстрый поиск по ключу, порядок не важен | `dict`/`set` |
| Постоянный доступ к минимуму или максимуму | `heapq` |
| Иерархические данные (файлы, DOM) | дерево |

## Проверить понимание

1. Какой порядок обхода (pre-order, in-order или post-order) бинарного
   дерева поиска (BST) возвращает элементы в отсортированном порядке?
2. В чём преимущество использования `heapq.nlargest(k, items)` по сравнению
   с `sorted(items, reverse=True)[:k]` при `k << len(items)`?

<details>
<summary>Разбор</summary>

1. In-order обход (левое поддерево -> корень -> правое поддерево). По
   определению BST все элементы слева меньше корня, а справа - больше,
   поэтому in-order обход обходит дерево строго по возрастанию значений.
2. `sorted()` выполняет полную сортировку массива за O(n log n). Алгоритм
   `heapq.nlargest` поддерживает min-кучу размера `k` и работает за
   O(n log k). При `k`, значительно меньшем `n`, это экономит процессорное
   время и память.

</details>

Дальше: [07_sorting_and_searching.md](07_sorting_and_searching.md).

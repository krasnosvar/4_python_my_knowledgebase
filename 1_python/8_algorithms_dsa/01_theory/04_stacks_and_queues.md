# Стек и очередь

## Стек (LIFO: last in, first out)

`list` - естественный стек в Python: операции `append` и `pop` (без
аргумента, с конца) выполняются за O(1) амортизированно.

```python
stack: list[int] = []
stack.append(1)
stack.append(2)
stack.append(3)
top = stack.pop()  # 3: последний добавленный уходит первым
```

**Важно**: вызов `pop(0)` (с начала списка) требует O(n), потому что
сдвигает все элементы. Стек должен работать только с концом списка.

### Типичное применение: проверка сбалансированности скобок

```python
def is_balanced(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack
```

Стек хранит открывающие скобки; при встрече закрывающей проверяем, что
верхний элемент стека ей соответствует.

### Типичное применение: вычисление выражений (RPN)

```python
def eval_rpn(tokens: list[str]) -> int:
    stack: list[int] = []
    ops = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: int(a / b),
    }
    for token in tokens:
        if token in ops:
            b, a = stack.pop(), stack.pop()  # порядок важен для - и /
            stack.append(ops[token](a, b))
        else:
            stack.append(int(token))
    return stack[0]
```

## Очередь (FIFO: first in, first out)

`collections.deque` - правильный выбор для очереди: операции `append` и
`popleft` выполняются за O(1). **Не используйте `list.pop(0)`** для очереди:
сложность O(n) на каждое извлечение из-за сдвига всех оставшихся элементов.

```python
from collections import deque

queue: deque[int] = deque()
queue.append(1)
queue.append(2)
first = queue.popleft()  # 1: первый добавленный уходит первым
```

### Типичное применение: обход в ширину (BFS)

**Граф** - набор вершин (узлов), часть которых соединены рёбрами: города и
дороги между ними, пользователи и их связи. В коде граф удобно хранить
словарём «вершина -> список соседей»: `{1: [2, 3], 2: [4], 3: [], 4: []}`.
Дерево - частный случай графа без циклов.

Обойти граф - посетить все вершины, достижимые из стартовой. Два основных
способа:

- **BFS (breadth-first search, обход в ширину)**: сначала все соседи
  старта, потом соседи соседей «волнами» по расстоянию. Использует
  **очередь**.
- **DFS (depth-first search, обход в глубину)**: идём по одному пути как
  можно дальше, упёрлись - возвращаемся назад.
  Использует **стек** (или рекурсию: см.
  [05_recursion_basics.md](05_recursion_basics.md)).

```python
from collections import deque

def bfs_levels(graph: dict[int, list[int]], start: int) -> list[list[int]]:
    visited = {start}
    queue = deque([start])
    levels = []
    while queue:
        level_size = len(queue)
        level = []
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        levels.append(level)
    return levels
```

Обработка по уровням (`level_size = len(queue)`) - стандартный паттерн BFS
для деревьев и графов, когда важна группировка по расстоянию от старта.

## Стек через две очереди и очередь через два стека

Классическое учебное упражнение на понимание структур данных: показать,
что одну структуру можно эмулировать другой ценой амортизированной
сложности операций (см. упражнение
[08_queue_using_two_stacks](../03_exercises/08_queue_using_two_stacks/main.py)).

## Приоритетная очередь: отдельная структура

Стек и очередь извлекают элементы строго по порядку добавления.
Когда нужно всегда извлекать **наименьший или наибольший** элемент,
используют кучу (heap), разобранную в следующей теме (`heapq`).

## Когда что выбрать

| Задача | Структура |
|---|---|
| Отмена действий, разбор скобок, DFS | стек (`list`) |
| Порядок поступления, BFS, окна rate-limit | очередь (`collections.deque`) |

## Проверить понимание

1. Почему для очереди в Python не рекомендуется использовать обычный `list`
   с операцией `list.pop(0)`?
2. Зачем в алгоритме обхода графа по уровням (BFS) сохранять
   `level_size = len(queue)` перед циклом извлечения вершин?

<details>
<summary>Разбор</summary>

1. Метод `list.pop(0)` удаляет первый элемент списка со сложностью O(n),
   вынуждая CPython сдвигать все оставшиеся элементы массива на один слот
   влево. Для эффективной очереди следует применять `collections.deque`, где
   `popleft()` выполняется за O(1).
2. При обходе текущего уровня в очередь добавляются соседи следующего уровня
   (`queue.append(neighbor)`). Фиксация `level_size` гарантирует, что
   внутренний цикл извлечёт ровно вершины текущего уровня и не начнёт
   преждевременно обрабатывать только что добавленных соседей.

</details>

Дальше: [05_recursion_basics.md](05_recursion_basics.md).

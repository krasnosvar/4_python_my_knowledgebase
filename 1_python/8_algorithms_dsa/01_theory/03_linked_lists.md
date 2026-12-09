# Связные списки

**Связный список** - цепочка узлов, где каждый узел хранит значение и
ссылку на следующий узел. В отличие от `list` (динамического массива, где
элементы лежат подряд и доступны по индексу), до `k`-го элемента связного
списка можно дойти только пройдя по ссылкам от начала.

В Python нет встроенного типа связного списка (`list` - это динамический
массив), но задачи на связные списки остаются полезным
упражнением на работу со ссылками и рекурсией. Сама
структура полезна там, где важны вставка и удаление в середине за O(1)
при наличии прямой ссылки на узел.

## Определение узла

```python
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass
class ListNode:
    value: int
    next: Optional["ListNode"] = None
```

## Обход

```python
def to_list(head: ListNode | None) -> list[int]:
    result = []
    node = head
    while node is not None:
        result.append(node.value)
        node = node.next
    return result
```

## Вставка и удаление

```python
def prepend(head: ListNode | None, value: int) -> ListNode:
    return ListNode(value, next=head)  # O(1): новый узел становится головой

def delete_value(head: ListNode | None, value: int) -> ListNode | None:
    dummy = ListNode(0, next=head)  # фиктивный узел перед головой
    prev, curr = dummy, head
    while curr is not None:
        if curr.value == value:
            prev.next = curr.next  # O(1) после нахождения узла
            break
        prev, curr = curr, curr.next
    return dummy.next
```

Приём **dummy node** (фиктивный узел перед головой) - стандартная техника,
убирающая специальный случай удаления или вставки в саму голову списка.

## Разворот списка (реверс)

Итеративный вариант, O(n) времени, O(1) памяти:

```python
def reverse(head: ListNode | None) -> ListNode | None:
    prev = None
    curr = head
    while curr is not None:
        next_node = curr.next  # сохранить следующий узел до перезаписи
        curr.next = prev       # развернуть указатель
        prev = curr
        curr = next_node
    return prev
```

Частая ошибка - забыть сохранить `curr.next` перед перезаписью, из-за чего
теряется остаток списка.

## Быстрый и медленный указатель (Floyd's cycle detection)

Определение середины списка и обнаружение цикла используют два
указателя, движущихся с разной скоростью:

```python
def find_middle(head: ListNode | None) -> ListNode | None:
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow  # когда fast дошёл до конца, slow находится в середине

def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:  # встретились: есть цикл
            return True
    return False
```

Если в списке цикл, `fast` (движется в 2 раза быстрее) неизбежно
нагонит `slow` изнутри цикла (сложность O(n) времени и O(1) памяти).

## Когда связный список реально уместен в Python

- Учебные задачи и тренировка работы с динамическими структурами памяти.
- Структуры с O(1) удалением произвольного узла (LRU-кэш на базе связного
  списка и словаря).
- Значимая вставка и удаление в начало без сдвига: в стандартной библиотеке
  для этого уже есть оптимизированный `collections.deque`.

В прикладном коде Python структуры `list` и `deque` почти всегда
предпочтительнее рукописного связного списка.

## Проверить понимание

1. Зачем при удалении узла из связного списка создают фиктивный узел
   (`dummy node`) перед головой списка?
2. Как алгоритм Флойда («черепаха и заяц») определяет наличие цикла в
   связном списке без затрат дополнительной памяти?

<details>
<summary>Разбор</summary>

1. Фиктивный узел `dummy.next = head` позволяет обрабатывать удаление самого
   первого узла (головы) точно так же, как и любого другого узла в середине
   списка, избавляя код от отдельных проверок `if head.value == target:`.
2. Быстрый указатель перемещается на два узла за шаг, а медленный - на один.
   Если цикла нет, быстрый указатель первым достигнет `None`. Если цикл
   есть, быстрый указатель зациклится и рано или поздно догонит медленный,
   сравнявшись с ним по ссылке `slow is fast`.

</details>

Дальше: [04_stacks_and_queues.md](04_stacks_and_queues.md).

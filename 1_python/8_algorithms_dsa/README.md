# Тема 8. Алгоритмы и структуры данных (Algorithms & DSA)

О-нотация как способ оценивать трудоёмкость решений, затем классические
структуры данных и алгоритмы на Python: массивы/строки, связные списки,
стек/очередь, рекурсия, деревья/хеш-таблицы, сортировка/поиск,
динамическое программирование.

## Зачем этот раздел

Код, который работает на 100 записях, может зависнуть на миллионе, и
разница обычно не в языке, а в выбранной структуре данных и алгоритме.
Этот раздел развивает алгоритмическое мышление: умение оценить, как
решение поведёт себя при росте данных, и выбрать структуру под задачу
(список или множество, очередь или стек, перебор или бинарный поиск).
Плюс практический бонус: алгоритмические задачи являются стандартной частью
технических собеседований. После раздела вы сможете оценивать сложность
своего кода в O-нотации и решать типовые задачи (два указателя, обход
дерева, мемоизация).

## Что нужно знать заранее

- [1_python_fundamentals](../1_python_fundamentals/) - циклы, коллекции
  (`list`/`dict`/`set`), функции, исключения.
- [3_oop](../3_oop/) - классы: узлы связного списка и дерева описаны как
  классы.
- Рекурсию отдельно знать не нужно: она объясняется в
  [05_recursion_basics.md](./01_theory/05_recursion_basics.md).

## Структура раздела

- **[01_theory/](./01_theory/)** - теория (порядок важен, каждый файл
  опирается на предыдущие):
  - [01_big_o_notation.md](./01_theory/01_big_o_notation.md) - О-нотация:
    как сравнивать решения по росту времени и памяти.
  - [02_arrays_and_strings.md](./01_theory/02_arrays_and_strings.md) - два
    указателя, скользящее окно, префиксные суммы.
  - [03_linked_lists.md](./01_theory/03_linked_lists.md) - связные списки.
  - [04_stacks_and_queues.md](./01_theory/04_stacks_and_queues.md) -
    стек, очередь, графы и обход в ширину (BFS).
  - [05_recursion_basics.md](./01_theory/05_recursion_basics.md) -
    рекурсия: базовый случай, переход, стек вызовов, лимит глубины.
  - [06_trees_and_hash_tables.md](./01_theory/06_trees_and_hash_tables.md)
    - деревья (рекурсивные обходы), хеш-таблицы, `heapq`.
  - [07_sorting_and_searching.md](./01_theory/07_sorting_and_searching.md)
    - сортировки (merge sort, quicksort), Timsort, бинарный поиск.
  - [08_dynamic_programming.md](./01_theory/08_dynamic_programming.md) -
    мемоизация и табуляция.
- **[02_examples/](./02_examples/)** - 8 runnable-примеров:
  - [01_big_o_complexity_demo](
    ./02_examples/01_big_o_complexity_demo/main.py) -
    замеры времени для O(1), O(n), O(n²).
  - [02_array_string_techniques](
    ./02_examples/02_array_string_techniques/main.py) -
    два указателя и техника скользящего окна.
  - [03_linked_list_implementation](
    ./02_examples/03_linked_list_implementation/main.py) -
    базовые операции с односвязным списком.
  - [04_stack_queue_implementation](
    ./02_examples/04_stack_queue_implementation/main.py) -
    стек на `list` и очередь на базе `collections.deque`.
  - [05_binary_tree_and_hash_table](
    ./02_examples/05_binary_tree_and_hash_table/main.py) -
    обходы дерева и поиск в хеш-таблице.
  - [06_sorting_algorithms](
    ./02_examples/06_sorting_algorithms/main.py) -
    реализация быстрой сортировки и сортировки слиянием.
  - [07_binary_search](
    ./02_examples/07_binary_search/main.py) -
    классический и предикатный бинарный поиск.
  - [08_recursion_and_memoization](
    ./02_examples/08_recursion_and_memoization/main.py) -
    рекурсивные вычисления с мемоизацией и табуляцией.
- **[03_exercises/](./03_exercises/)** - 13 задач:
  - [01_two_sum](./03_exercises/01_two_sum/main.py) -
    поиск двух слагаемых через хеш-таблицу.
  - [02_reverse_string_inplace](
    ./03_exercises/02_reverse_string_inplace/main.py) -
    разворот массива на месте двумя указателями.
  - [03_valid_parentheses](./03_exercises/03_valid_parentheses/main.py) -
    проверка сбалансированности скобок стеком.
  - [04_reverse_linked_list](
    ./03_exercises/04_reverse_linked_list/main.py) -
    разворот односвязного списка.
  - [05_detect_cycle_linked_list](
    ./03_exercises/05_detect_cycle_linked_list/main.py) -
    поиск цикла алгоритмом Флойда.
  - [06_merge_sorted_lists](./03_exercises/06_merge_sorted_lists/main.py) -
    слияние двух отсортированных списков.
  - [07_binary_search_rotated](
    ./03_exercises/07_binary_search_rotated/main.py) -
    поиск в циклическом сдвинутом массиве.
  - [08_queue_using_two_stacks](
    ./03_exercises/08_queue_using_two_stacks/main.py) -
    эмуляция очереди на двух стеках.
  - [09_top_k_frequent](./03_exercises/09_top_k_frequent/main.py) -
    поиск K частых элементов через кучу.
  - [10_binary_tree_level_order](
    ./03_exercises/10_binary_tree_level_order/main.py) -
    поуровневый обход дерева (BFS).
  - [11_longest_common_subsequence](
    ./03_exercises/11_longest_common_subsequence/main.py) -
    наибольшая общая подпоследовательность (2D DP).
  - [12_coin_change](./03_exercises/12_coin_change/main.py) -
    размен монет минимальным количеством (1D DP).
  - [13_membership_performance](
    ./03_exercises/13_membership_performance/main.py) -
    сравнение скорости поиска в `list` и `set`.
- **[04_exercises_answers/](./04_exercises_answers/)** - готовые решения.

## Как проходить

1. `01_big_o_notation.md`: без него сравнение алгоритмов будет интуитивным,
   а не осознанным.
2. Дальше темы проходить строго по порядку (`02` -> `08`): каждая
   опирается на предыдущие.
3. `03_exercises` организованы по возрастанию сложности: от `two_sum` до
   динамического программирования на 2D-таблице.

## Запуск примеров и упражнений

```bash
python 02_examples/01_big_o_complexity_demo/main.py
python 03_exercises/01_two_sum/main.py
```

## Когда двигаться дальше

Когда можете оценить сложность своего решения в O-нотации, без подсказки
решить задачи лёгкого и среднего уровня из `03_exercises` и объяснить,
почему `two_sum` через словарь быстрее вложенного цикла, переходите к
[9_under_the_hood](../9_under_the_hood/). Задачи сложного уровня
(динамическое программирование) можно оставить на потом и вернуться к
ним позже.

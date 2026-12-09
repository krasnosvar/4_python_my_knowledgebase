# Упражнения: algorithms_dsa

Набор задач разного уровня сложности для развития алгоритмического
мышления: от базовой работы с массивами и стеком до динамического
программирования. Каждая задача представляет собой отдельный скрипт `main.py`
с `TODO` и проверками через `assert`.

Запуск задания: `python 03_exercises/01_two_sum/main.py`

Ответы: `python 04_exercises_answers/01_two_sum/main.py`

## Лёгкий уровень

1. [01_two_sum](01_two_sum/main.py) -
   массивы, хеш-таблица.
2. [02_reverse_string_inplace](02_reverse_string_inplace/main.py) -
   строки, два указателя.
3. [03_valid_parentheses](03_valid_parentheses/main.py) -
   стек.
4. [04_reverse_linked_list](04_reverse_linked_list/main.py) -
   связный список.

## Средний уровень

5. [05_detect_cycle_linked_list](05_detect_cycle_linked_list/main.py) -
   связный список, алгоритм Флойда (slow/fast pointers).
6. [06_merge_sorted_lists](06_merge_sorted_lists/main.py) -
   связный список, слияние.
7. [07_binary_search_rotated](07_binary_search_rotated/main.py) -
   модифицированный бинарный поиск в сдвинутом массиве.
8. [08_queue_using_two_stacks](08_queue_using_two_stacks/main.py) -
   эмуляция очереди через два стека.
9. [09_top_k_frequent](09_top_k_frequent/main.py) -
   куча (`heapq`) + хеш-таблица.
10. [10_binary_tree_level_order](10_binary_tree_level_order/main.py) -
    бинарное дерево, поуровневый обход (BFS).

## Сложный уровень

11. [11_longest_common_subsequence](
    11_longest_common_subsequence/main.py) -
    динамическое программирование (2D DP).
12. [12_coin_change](12_coin_change/main.py) -
    динамическое программирование (1D DP).
13. [13_membership_performance](
    13_membership_performance/main.py) -
    сравнение скорости проверки принадлежности в `list` и `set`.

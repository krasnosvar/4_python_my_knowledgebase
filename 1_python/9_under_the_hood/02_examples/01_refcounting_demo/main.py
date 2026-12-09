"""
Модель памяти CPython: размер объектов (sys.getsizeof), кэширование
малых целых чисел, отслеживание дельты счётчика ссылок (sys.getrefcount)
и мгновенный вызов __del__ при достижении нуля ссылок.

Запуск: python3 main.py
"""
from __future__ import annotations

import sys


def demo_sizes_and_caching() -> None:
    print("--- размер объектов в куче (sys.getsizeof) ---")
    print(f"int(0):          {sys.getsizeof(0)} байт")
    print(f"пустой list []:  {sys.getsizeof([])} байт")
    print(f"list [1, 2, 3]:  {sys.getsizeof([1, 2, 3])} байт")

    a = 100
    b = 100
    print(f"кэш малых int (-5..256): 100 is 100 -> {a is b}")


def demo_refcount_deltas() -> None:
    print("\n--- дельта счётчика ссылок (sys.getrefcount) ---")

    class Widget:
        pass

    w = Widget()
    # В Python <=3.13 getrefcount(w) возвращает 2 (+1 временная ссылка),
    # а в Python 3.14+ возвращает 1 за счёт инструкции LOAD_FAST_BORROW.
    # Поэтому всегда смотрим на дельту относительно базового уровня base:
    base = sys.getrefcount(w)
    delta0 = sys.getrefcount(w) - base
    print(f"после создания (база = {base}):          +{delta0}")

    other_ref = w
    print(f"после other_ref = w:                 +{sys.getrefcount(w) - base}")

    container = [w]
    print(f"после добавления в list:             +{sys.getrefcount(w) - base}")

    del other_ref
    print(f"после del other_ref:                 +{sys.getrefcount(w) - base}")

    container.clear()
    print(f"после container.clear():             +{sys.getrefcount(w) - base}")


def demo_immediate_destruction() -> None:
    print("\n--- немедленное уничтожение при refcount == 0 ---")

    class Loud:
        def __del__(self) -> None:
            print("Loud уничтожен немедленно (refcount дошёл до 0)")

    loud = Loud()
    print("перед del loud")
    del loud
    print("после del loud (сообщение выше уже выведено)")


def main() -> None:
    demo_sizes_and_caching()
    demo_refcount_deltas()
    demo_immediate_destruction()


if __name__ == "__main__":
    main()

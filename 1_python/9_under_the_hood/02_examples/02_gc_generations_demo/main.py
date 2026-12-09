"""
Модуль gc: циклические ссылки, которые подсчёт ссылок не может собрать сам,
сборка через gc.collect() и предотвращение цикла с помощью weakref.

Запуск: python3 main.py
"""
from __future__ import annotations

import gc
import weakref


class Node:
    def __init__(self, name: str) -> None:
        self.name = name
        self.other: Node | None = None

    def __del__(self) -> None:
        print(f"Node({self.name!r}) уничтожен")


def demo_cycle_needs_gc() -> None:
    print("--- цикл ссылок: подсчёт ссылок не справляется сам ---")
    gc.disable()  # отключаем автоматический GC, чтобы показать эффект явно

    a = Node("a")
    b = Node("b")
    a.other = b
    b.other = a

    del a
    del b
    print("после del a, del b: сообщений об уничтожении ещё нет (цикл жив)")

    collected = gc.collect()
    print(f"gc.collect() нашёл и уничтожил объектов: {collected}")

    gc.enable()


def demo_weakref_avoids_cycle() -> None:
    print("\n--- weakref: изначально не создаём цикл ---")

    class Parent:
        def __init__(self) -> None:
            self.children: list[Child] = []

        def __del__(self) -> None:
            print("Parent уничтожен немедленно (refcounting сработал сам)")

    class Child:
        def __init__(self, parent: Parent) -> None:
            self.parent = weakref.ref(parent)  # слабая ссылка - без цикла

        def __del__(self) -> None:
            print("Child уничтожен немедленно (refcounting сработал сам)")

    parent = Parent()
    child = Child(parent)
    parent.children.append(child)

    del child
    del parent
    print("объекты удалены через обычный del - сообщения уже выведены выше")


def demo_is_tracked() -> None:
    print("\n--- gc.is_tracked: какие объекты отслеживает GC ---")
    print(f"list [1, 2]:    {gc.is_tracked([1, 2])}")
    print(f"tuple (1, 2):   {gc.is_tracked((1, 2))}")
    print(f"tuple ([1], 2): {gc.is_tracked(([1], 2))}")
    print(f"str 'hello':    {gc.is_tracked('hello')}")


def main() -> None:
    demo_cycle_needs_gc()
    demo_weakref_avoids_cycle()
    demo_is_tracked()


if __name__ == "__main__":
    main()

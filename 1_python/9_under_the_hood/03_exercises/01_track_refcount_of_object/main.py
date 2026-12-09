"""
Задача: написать функцию, которая возвращает счётчик ссылок объекта
(sys.getrefcount(obj) - 1), и показать, как он меняется при добавлении
и удалении ссылок относительно базового уровня.

Запусти: python3 main.py
"""
from __future__ import annotations

import sys


def clean_refcount(obj) -> int:
    """
    TODO: вернуть sys.getrefcount(obj) - 1.
    """
    raise NotImplementedError


def main() -> None:
    checks_passed = 0
    total_checks = 4

    class Widget:
        pass

    w = Widget()
    base = clean_refcount(w)

    ref2 = w
    assert clean_refcount(w) == base + 1, (
        "после ref2 = w refcount должен вырасти на 1"
    )
    checks_passed += 1

    container = [w]
    assert clean_refcount(w) == base + 2, (
        "после добавления в list refcount должен вырасти ещё на 1"
    )
    checks_passed += 1

    del ref2
    assert clean_refcount(w) == base + 1, (
        "после del ref2 refcount должен уменьшиться на 1"
    )
    checks_passed += 1

    container.clear()
    assert clean_refcount(w) == base, (
        "после container.clear() refcount должен вернуться к base"
    )
    checks_passed += 1

    print(f"{checks_passed}/{total_checks} проверок пройдено")


if __name__ == "__main__":
    main()

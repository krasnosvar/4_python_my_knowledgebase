"""Упражнение: контекст-менеджер на классе с гарантированной очисткой.

Требует классов (`class`, `__init__`, `self`) - их разбирает раздел 3_oop.
Если он ещё не пройден, отложите это упражнение и вернитесь после него.
"""


events: list[str] = []


class ManagedResource:
    def __init__(self, name: str):
        self.name = name

    def __enter__(self):
        # TODO: зарегистрировать в events строку f"open:{self.name}"
        # и вернуть self.
        raise NotImplementedError

    def __exit__(self, exc_type, exc_value, traceback):
        # TODO: зарегистрировать в events строку f"close:{self.name}"
        # независимо от того, было ли исключение.
        # было исключение или нет. Исключение НЕ подавлять (вернуть False/None).
        raise NotImplementedError


if __name__ == "__main__":
    checks_passed = 0
    total_checks = 3

    events.clear()
    with ManagedResource("db") as res:
        assert res.name == "db"
        checks_passed += 1
    assert events == ["open:db", "close:db"], f"FAIL: {events}"
    checks_passed += 1

    events.clear()
    try:
        with ManagedResource("cache") as res:
            raise ValueError("бум")
    except ValueError:
        pass
    else:
        raise AssertionError(
            "FAIL: исключение должно было пробрасываться наружу"
        )

    assert events == ["open:cache", "close:cache"], (
        f"FAIL: очистка не произошла: {events}"
    )
    checks_passed += 1

    print(f"\n{checks_passed}/{total_checks} проверок пройдено")

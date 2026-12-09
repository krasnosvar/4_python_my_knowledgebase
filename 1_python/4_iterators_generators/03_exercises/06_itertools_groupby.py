"""
Задача: сгруппировать записи по полю department, используя itertools.groupby.
Помните: groupby группирует только соседние элементы с одинаковым ключом,
поэтому вход нужно предварительно отсортировать по тому же ключу.
"""

from __future__ import annotations

from typing import TypedDict


class Employee(TypedDict):
    name: str
    department: str


EMPLOYEES: list[Employee] = [
    {"name": "Алиса", "department": "Engineering"},
    {"name": "Борис", "department": "Sales"},
    {"name": "Виктор", "department": "Engineering"},
    {"name": "Галина", "department": "Marketing"},
    {"name": "Дмитрий", "department": "Sales"},
    {"name": "Елена", "department": "Engineering"},
]


def group_by_department(employees: list[Employee]) -> dict[str, list[str]]:
    """Возвращает словарь {отдел: [имена сотрудников]}, где для каждого
    отдела собраны имена ВСЕХ сотрудников этого отдела (порядок внутри
    списка неважен, порядок отделов в словаре не важен)."""
    # TODO: отсортируйте employees по 'department', затем используйте
    # itertools.groupby для группировки. Не забудьте материализовать
    # каждую группу (list(group)) прежде чем перейти к следующей.
    raise NotImplementedError


def main() -> None:
    checks_passed = 0
    total_checks = 4

    result = group_by_department(EMPLOYEES)

    expected_depts = {"Engineering", "Sales", "Marketing"}
    assert set(result.keys()) == expected_depts, result.keys()
    checks_passed += 1
    expected_eng = ["Алиса", "Виктор", "Елена"]
    assert sorted(result["Engineering"]) == expected_eng, result["Engineering"]
    checks_passed += 1
    assert sorted(result["Sales"]) == ["Борис", "Дмитрий"], result["Sales"]
    checks_passed += 1
    assert sorted(result["Marketing"]) == ["Галина"], result["Marketing"]
    checks_passed += 1

    print(f"\n{checks_passed}/{total_checks} проверок пройдено")


if __name__ == "__main__":
    main()

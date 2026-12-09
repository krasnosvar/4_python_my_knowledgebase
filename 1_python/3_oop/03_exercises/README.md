# Упражнения: объектно-ориентированное программирование

Запуск задач: `python 03_exercises/01_magic_methods_vector.py` и т. д.

Каждый файл содержит собственную встроенную самопроверку и печатает `PASS`
при успехе или `FAIL` при ошибке. Пока упражнение не решено, файл падает с
ошибкой `NotImplementedError`, `TypeError` или `AttributeError`.

## Список упражнений

1. [01_magic_methods_vector.py](./01_magic_methods_vector.py) - класс
   2D-вектора с dunder-методами арифметики и строкового представления.
2. [02_inheritance_super.py](./02_inheritance_super.py) - базовое
   наследование и расширение инициализации через `super().__init__()`.
3. [03_mro_diamond.py](./03_mro_diamond.py) - ромбовидное наследование и
   кооперативный вызов методов по цепочке MRO.
4. [04_mixin.py](./04_mixin.py) - класс-примесь (миксин) для сериализации
   атрибутов объекта в словарь и JSON.
5. [05_dataclass_refactor.py](./05_dataclass_refactor.py) - рефакторинг
   класса данных в `@dataclass` с проверками в `__post_init__`.
6. [06_property_validation.py](./06_property_validation.py) - валидация
   и инкапсуляция атрибутов с помощью декоратора `@property`.
7. [07_protocol_duck_typing.py](./07_protocol_duck_typing.py) - структурный
   контракт через `typing.Protocol` без наследования.
8. [08_solid_srp_refactor.py](./08_solid_srp_refactor.py) - разделение
   монолитного класса по принципу единственной ответственности (SRP).
9. [09_hashable_key.py](./09_hashable_key.py) - реализация согласованных
   методов `__eq__` и `__hash__` для ключей словаря.

Ответы: эталонные решения находятся в `04_exercises_answers/` под теми же
именами файлов.

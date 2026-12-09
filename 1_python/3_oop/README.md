# Тема 3. Объектно-ориентированное программирование (OOP)

Этот раздел посвящён объектно-ориентированному программированию в
Python: от создания первых классов и dunder-методов до множественного
наследования, C3-линеаризации, dataclasses, инкапсуляции, протоколов и
принципов SOLID.

## Зачем этот раздел

Почти весь реальный Python-код - веб-фреймворки, ORM, тестовые
библиотеки - построен на классах. Модели Django, схемы Pydantic, клиенты
баз данных, даже каждое исключение - всё это классы. Без понимания ООП
такой код читается как набор непонятной магии. После этого раздела вы
сможете уверенно читать чужой объектный код и проектировать свои классы:
выбирать между композицией и наследованием, применять dataclasses,
контролировать доступ через `@property` и писать расширяемый код по
принципам SOLID.

Раздел начинается с нуля:
[01_what_is_a_class.md](./01_theory/01_what_is_a_class.md) написан так,
чтобы его мог освоить читатель без предварительного опыта ООП. Единственное,
что предполагается заранее, - базовые функции и исключения
(`raise ValueError(...)`), разобранные в
[07_exceptions](../1_python_fundamentals/07_exceptions/README.md).

## Что нужно знать заранее

- [1_python_fundamentals](../1_python_fundamentals/README.md) целиком,
  особенно коллекции
  ([05_collections](../1_python_fundamentals/05_collections/README.md)) и
  исключения
  ([07_exceptions](../1_python_fundamentals/07_exceptions/README.md)).
- [2_functions_and_decorators](../2_functions_and_decorators/README.md) -
  лямбды, `*args`/`**kwargs`, декораторы (декоратор `@property` и
  `@dataclass` используют этот синтаксис).

## Структура раздела

* **[01_theory/](./01_theory/)** - теория (читать по порядку):
  * [01_what_is_a_class.md](./01_theory/01_what_is_a_class.md) - с нуля:
    зачем нужны классы, класс и объект, атрибуты, методы, `self`,
    конструктор `__init__`.
  * [02_classes_and_magic_methods.md
    ](./01_theory/02_classes_and_magic_methods.md) - `__init__`/`__new__`,
    `__repr__` против `__str__`, `__eq__` и хешируемость, протокол
    контейнеров, перегрузка операторов.
  * [03_inheritance_and_super.md
    ](./01_theory/03_inheritance_and_super.md) - одиночное наследование,
    переопределение методов, кооперативный вызов `super()`.
  * [04_mro_and_mixins.md](./01_theory/04_mro_and_mixins.md) -
    множественное наследование, C3-линеаризация, MRO, ромбовидное
    наследование, миксины.
  * [05_dataclasses.md](./01_theory/05_dataclasses.md) - `@dataclass`,
    `field(default_factory=...)`, `frozen=True`, `__post_init__`,
    `order=True`.
  * [06_property_and_encapsulation.md
    ](./01_theory/06_property_and_encapsulation.md) - `@property`,
    сеттеры, name mangling, соглашения об инкапсуляции.
  * [07_duck_typing_and_protocols.md
    ](./01_theory/07_duck_typing_and_protocols.md) - утиная типизация,
    `abc.ABC` против `typing.Protocol`.
  * [08_solid_in_python.md](./01_theory/08_solid_in_python.md) -
    принципы SOLID на практике в Python с примерами до и после.
* **[02_examples/](./02_examples/)** - практические примеры:
  * [01_cli_utilities.py](./02_examples/01_cli_utilities.py) - команды
    CLI на `typing.Protocol` и `@dataclass` для конфигурации.
  * [02_system_infrastructure.py
    ](./02_examples/02_system_infrastructure.py) - миксины в сервисах
    мониторинга и инспекция `__mro__`.
  * [03_product_backend.py](./02_examples/03_product_backend.py) -
    рефакторинг сервиса заказов по SOLID и value-объект `Money`.
* **[03_exercises/](./03_exercises/)** - задачи с автопроверкой:
  * `01_magic_methods_vector` - класс `Vector` с dunder-методами.
  * `02_inheritance_super` - иерархия классов с `super().__init__()`.
  * `03_mro_diamond` - ромбовидное наследование и порядок MRO.
  * `04_mixin` - переиспользуемый класс-миксин для сериализации.
  * `05_dataclass_refactor` - превращение класса в `@dataclass`.
  * `06_property_validation` - валидация значений через `@property`.
  * `07_protocol_duck_typing` - контракт через `typing.Protocol`.
  * `08_solid_srp_refactor` - разделение класса по принципу SRP.
  * `09_hashable_key` - реализация `__eq__` и `__hash__` для ключей.
* **[04_exercises_answers/](./04_exercises_answers/)** - эталонные решения.

## Как проходить тему

1. Прочитайте теорию по порядку от `01` до `08`, начиная с
   [01_what_is_a_class.md](./01_theory/01_what_is_a_class.md).
2. Запустите и изучите примеры из `02_examples/`:
   ```bash
   python 02_examples/01_cli_utilities.py
   ```
3. Выполните задачи в `03_exercises/`. Запустите файл для проверки:
   ```bash
   python 03_exercises/01_magic_methods_vector.py
   ```
4. Сверьтесь с эталонными ответами в `04_exercises_answers/`.

## Когда двигаться дальше

Когда можете объяснить разницу между `__repr__` и `__str__`, предсказать
MRO при множественном наследовании, понимаете, почему `Square(Rectangle)`
ломает LSP, и умеете выбирать между `ABC`, `@dataclass` и `Protocol` под
задачу, - переходите к
[4_iterators_generators](../4_iterators_generators/README.md).

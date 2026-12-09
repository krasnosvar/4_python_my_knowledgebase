# `yield from` и подгенераторы

`yield from` делегирует итерацию вложенному iterable или генератору,
экономя ручной цикл и корректно прокидывая не только значения, но и
исключения, вызовы `send` и возвращаемое значение.

## Наивный вариант без `yield from`

```python
def flatten_naive(nested):
    for group in nested:
        for item in group:
            yield item
```

Работает, но это только «прокидывание значений». Если внутренний
генератор поддерживает `send()`/`throw()` или имеет `return`-значение -
вручную протащить это через цикл сложно и многословно.

## С `yield from`

```python
def flatten(nested):
    for group in nested:
        yield from group
```

`yield from group` делает три вещи одновременно:

1. Перебирает `group` и отдаёт наружу каждое его значение - как обычный
   `for` + `yield`.
2. Если во внешний генератор придёт `send(value)` или `throw(exc)`,
   пока он внутри `yield from group` - Python перенаправит это
   **напрямую во внутренний генератор `group`**, минуя обёртку.
3. Когда `group` является генератором и завершается через `return value`,
   всё выражение `yield from group` **возвращает это `value`** как
   результат выражения (значение из `StopIteration.value`).

## Пример: значение из `return` подгенератора

```python
def inner():
    yield 1
    yield 2
    return "готово"

def outer():
    result = yield from inner()
    print("inner вернул:", result)
    yield 3

list(outer())
# выведет "inner вернул: готово"
# вернёт [1, 2, 3]
```

Без `yield from` пришлось бы вручную перехватывать `StopIteration` из
`inner()` и извлекать `.value` - именно так и делали до появления
`yield from` в Python 3.3.

## Типичные применения

* **Flatten** вложенных структур произвольной глубины (списки списков,
  дерево категорий) - рекурсивный генератор с `yield from` на самого себя.
* **Композиция пайплайнов** - разбиение сложной генерации данных на
  несколько независимых функций без лишних ручных циклов.
* **Делегирование корутин** на генераторах (исторический подход до
  `async`/`await`) - прозрачная передача управления и данных.

```python
def flatten_deep(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten_deep(item)  # рекурсивное делегирование
        else:
            yield item

list(flatten_deep([1, [2, 3, [4, 5]], 6]))  # [1, 2, 3, 4, 5, 6]
```

## Проверить понимание

1. Что вернёт выражение `result = yield from subgen()`, если внутри
функции `subgen` написано `return 42`?

<details>
<summary>Разбор</summary>

Выражение вернёт `42`. При завершении подгенератора инструкция `return 42`
выбрасывает `StopIteration(42)`, а конструкция `yield from` автоматически
перехватывает это исключение и возвращает сохранённое в нём значение.

</details>

2. В чём преимущество `yield from subgen()` перед циклом
`for x in subgen(): yield x` при отправке данных через `send()`?

<details>
<summary>Разбор</summary>

В обычном цикле `for` вызов `outer.send(val)` невозможно напрямую
передать внутрь `subgen`. Конструкция `yield from` создаёт прямой
двусторонний канал, прозрачно транслируя вызовы `send()` и `throw()`
напрямую в активный подгенератор.

</details>

Дальше: [04_laziness_and_memory.md](04_laziness_and_memory.md) -
ленивые вычисления, профилирование памяти и потоковая обработка.

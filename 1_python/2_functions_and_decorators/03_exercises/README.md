# Упражнения: функции и декораторы

Запуск задачи: `python 03_exercises/01_closure_counter.py` и т. д.

Каждый файл содержит `# TODO:` с описанием того, что нужно реализовать,
и встроенную самопроверку, которая печатает `PASS` при успехе и падает с
`AssertionError`/`FAIL` при ошибке. Пока `TODO` не выполнен, файл
выбрасывает `NotImplementedError`.

## Список упражнений

1. [01_closure_counter.py](./01_closure_counter.py) - замыкание-счётчик
   без утечки внутреннего состояния наружу.
2. [02_late_binding_bug.py](./02_late_binding_bug.py) - исправление ошибки
   позднего связывания переменной цикла.
3. [03_simple_decorator.py](./03_simple_decorator.py) - декоратор
   `@timed`, измеряющий время и сохраняющий метаданные функции.
4. [04_decorator_with_args.py](./04_decorator_with_args.py) -
   декоратор-фабрика `@retry(times)` для повторных попыток вызова.
5. [05_args_kwargs_wrapper.py](./05_args_kwargs_wrapper.py) - прозрачный
   декоратор `@log_calls`, пробрасывающий любые аргументы.
6. [06_context_manager_class.py](./06_context_manager_class.py) -
   контекст-менеджер на классе с методами `__enter__` и `__exit__`.
7. [07_context_manager_generator.py](./07_context_manager_generator.py) -
   контекст-менеджер через `@contextlib.contextmanager`.
8. [08_lambda_sort_key.py](./08_lambda_sort_key.py) - сортировка
   структурированных записей по составному ключу через `lambda`.

Ответы: эталонные решения лежат в `04_exercises_answers/` под теми же
именами файлов.

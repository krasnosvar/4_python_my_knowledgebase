---
name: narrative-audit
description: >-
  Use when the user asks to check a section of this Python knowledge base
  for choppy narrative ("рваное повествование"), band-aid glossaries,
  Clarity Principle violations, or to normalize formatting (80-char lines,
  no long dashes). Produces a per-file spec, delegates edits to cheap
  subagents and verifies with a repo-wide script.
---

# Narrative audit

## 1. Аудит (читать целиком, не по диагонали)

Для каждого `01_theory/NN_*.md` проверить по списку из раздела
"Связное повествование" в `.agents/AGENTS.md`. Дополнительно сверить файл
с тем, что учат более ранние уроки секции и предыдущие секции.

Быстрый поиск заплаток:

```bash
grep -rnE "Пара терминов|Несколько терминов|Пояснения к терминам|\
встретятся ниже|понадобятся ниже|абзаца выше" --include='*.md' .
```

## 2. ТЗ для исполнителя

Писать ТЗ по файлам: путь, номера строк, что не так, чем заменить.
Всегда включать жёсткие правила (таблицы не ломать и не превращать
в списки, строки таблиц могут быть длиннее 80): строки <= 80,
нет длинных тире (em/en dash),
имена
файлов не менять, без `git commit` и worktree, зона ответственности
ограничена перечисленными папками. Требовать запуск самопроверки
перед ответом.

## 3. Исполнение

`invoke_subagent` с `Model="flash"`, по одному субагенту на непересекающиеся
папки, параллельно. Тяжёлая модель сама файлы не правит.

## 4. Проверка (сквозная, по всему репозиторию)

Скрипт: [check_repo.py](./scripts/check_repo.py). Запуск из корня:

```bash
python3 .agents/skills/narrative-audit/scripts/check_repo.py
```

Он проверяет длинные строки (кроме строк таблиц `|...|`), длинные
тире, баланс ```` ``` ````, битые
относительные ссылки, CJK и слова из смеси латиницы и кириллицы,
синтаксис `.py`. Ожидаемый итог: везде `0`. Затем запустить примеры и
ответы (код 0) и убедиться, что упражнения бросают `NotImplementedError`
(исключения описаны в `.agents/AGENTS.md`).

После прогона удалить `.pytest_cache` и `__pycache__`.

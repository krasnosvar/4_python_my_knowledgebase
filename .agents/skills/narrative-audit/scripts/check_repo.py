"""Сквозная проверка формата базы знаний. Запуск из корня репозитория."""
import ast
import os
import re
import sys

SKIP = ("./.git", "./.pytest_cache", "./.agents/AGENTS.md")
URL = ("http://", "https://", "mailto:", "#")
MIXED = re.compile(r"\b\w*(?:[а-яё][a-z]|[a-z][а-яё])\w*\b", re.I)
problems = {k: [] for k in
            ("long", "dash", "fence", "link", "cjk", "mixed", "ast")}

for dp, _, names in sorted(os.walk(".")):
    if dp.startswith(SKIP[:2]):
        continue
    for name in sorted(names):
        if not name.endswith((".md", ".py")):
            continue
        path = os.path.join(dp, name)
        if path in SKIP:
            continue
        text = open(path, encoding="utf-8").read()
        lines = text.splitlines()
        if "\u2014" in text or "\u2013" in text:
            problems["dash"].append(path)
        for i, line in enumerate(lines, 1):
            if len(line) > 80 and not line.lstrip().startswith("|"):
                problems["long"].append(f"{path}:{i}")
            if re.search(r"[\u4e00-\u9fff]", line):
                problems["cjk"].append(f"{path}:{i}")
            for m in MIXED.finditer(line):
                if m.start() == 0 or line[m.start() - 1] != "\\":
                    problems["mixed"].append(f"{path}:{i}:{m.group(0)}")
        if name.endswith(".py"):
            try:
                ast.parse(text, filename=path)
            except SyntaxError as err:
                problems["ast"].append(f"{path}: {err}")
            continue
        fences = sum(1 for x in lines if x.lstrip().startswith("```"))
        if fences % 2:
            problems["fence"].append(path)
        in_fence = False
        for i, line in enumerate(lines, 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
            if in_fence:
                continue
            for m in re.finditer(r"\]\(([^)]+)\)", line):
                target = m.group(1).strip()
                if target.startswith(URL):
                    continue
                rel = target.split("#")[0]
                if rel and not os.path.exists(
                        os.path.normpath(os.path.join(dp, rel))):
                    problems["link"].append(f"{path}:{i}: {target}")

for key, items in problems.items():
    print(f"{key}: {len(items)}")
    for item in items[:10]:
        print("  ", item)
sys.exit(1 if any(problems.values()) else 0)

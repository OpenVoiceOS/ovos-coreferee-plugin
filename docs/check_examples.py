#!/usr/bin/env python3
"""Compare the tables and recorded results in the pages with the source files.

Reads the sources as text or as an AST. Never imports the package.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
PARSER = (ROOT / "ovos_coreferee/parser.py").read_text()
TRIPLES = (ROOT / "ovos_coreferee/triples.py").read_text()
OPM = (ROOT / "ovos_coreferee/opm.py").read_text()
PROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]

errors = []
compared = 0


def check(what, documented, actual):
    global compared
    compared += 1
    if documented != actual:
        errors.append(f"{what}: page {documented!r}, source {actual!r}")


def table(name):
    """Rows of the one table that follows `<!-- table: name -->`."""
    for page in PAGES:
        text = page.read_text()
        marker = f"<!-- table: {name} -->\n"
        if marker not in text:
            continue
        lines = text.split(marker, 1)[1].split("\n\n", 1)[0].strip().splitlines()
        return [[c.strip() for c in line.strip("|").split("|")] for line in lines[2:]]
    errors.append(f"table {name}: no page holds it")
    return []


def bare(cell):
    return cell.strip("`")


def init_defaults(source, class_name):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.ClassDef) and node.name == class_name:
            init = next(f for f in node.body
                        if isinstance(f, ast.FunctionDef) and f.name == "__init__")
            args = init.args.args[-len(init.args.defaults):]
            return {a.arg: ast.literal_eval(d) for a, d in zip(args, init.args.defaults)}
    raise SystemExit(f"class {class_name} not found")


# entry points
check("entry points",
      {tuple(bare(c) for c in row) for row in table("entry-points")},
      {(group, name, target)
       for group, items in PROJECT["entry-points"].items()
       for name, target in items.items()})

# constructor defaults
check("parser arguments",
      {bare(r[0]): json.loads(bare(r[1])) for r in table("parser-args")},
      init_defaults(PARSER, "CorefereeParser"))
check("transformer attributes",
      {bare(r[0]): json.loads(bare(r[1])) for r in table("transformer")},
      init_defaults(OPM, "CorefereeNormalizerPlugin"))

# triples configuration keys: every self.config.get(...) in triples.py
keys = {}
for node in ast.walk(ast.parse(TRIPLES)):
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "get" and ast.unparse(node.func.value) == "self.config"):
        keys[node.args[0].value] = node.args[1].value if len(node.args) > 1 else None
check("triples configuration",
      {bare(r[0]): None if r[1] == "unset" else json.loads(bare(r[1]))
       for r in table("triples-config")},
      keys)

# spaCy model names
check("spaCy models",
      {bare(r[0]) for r in table("models") if r[1].startswith("spaCy")},
      set(re.findall(r'"(en_core_web_\w+)"', PARSER)))

# pronoun words with a rule
words = set()
for group in re.findall(r"tok\.text\.lower\(\) in \[([^\]]*)\]", PARSER):
    words.update(ast.literal_eval(f"[{group}]"))
check("pronoun rules",
      {w for r in table("rules") for w in re.findall(r"`([^`]+)`", r[0])},
      words)

# results recorded in the comments of the two __main__ blocks
recorded, source_text = {}, None
for line in PARSER.split('if __name__ == "__main__":', 1)[1].splitlines():
    result = re.match(r"\s*#\s{4,}(\S.*)$", line)
    text = re.match(r"\s*# (\S.*)$", line)
    if result and source_text:
        recorded[source_text] = result.group(1)
    elif text:
        source_text = text.group(1)
triples = set(re.findall(r"^\s*# (\('.*'\))$", TRIPLES, re.M))

for text, result in table("examples"):
    check(f"result of {text!r}", result, recorded.get(text))

config_names = {n for items in PROJECT["entry-points"].values() for n in items}
for page in PAGES:
    body = page.read_text()
    for block in re.findall(r"```python\n(.*?)```", body, re.S):
        inputs = re.findall(r'replace_corefs\("(.*?)"\)', block)
        for line in block.splitlines():
            if not line.startswith("# "):
                continue
            out = line[2:]
            if out.startswith("("):
                check(f"{page.name} triple", out, out if out in triples else None)
            else:
                check(f"{page.name} output", out, recorded.get(inputs[0]) if inputs else None)
    for item in re.findall(r"`(\('[^`]*'\))`", body):
        check(f"{page.name} triple", item, item if item in triples else None)
    for block in re.findall(r"```json\n(.*?)```", body, re.S):
        config = json.loads(block)
        names = list(config.get("utterance_transformers", {}))
        names += [config["coref"]["module"]] if "coref" in config else []
        for name in names:
            check(f"{page.name} plugin name", name, name if name in config_names else None)

print(f"pages: {len(PAGES)}, comparisons: {compared}, differences: {len(errors)}")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)

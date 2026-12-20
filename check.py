#!/usr/bin/env python3
"""Check that .gitmodules, pinned submodule commits and the README assessment table agree."""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
errors = []

paths = set(re.findall(r"^\s*path\s*=\s*(\S+)", (root / ".gitmodules").read_text(), re.M))
sources = {p.removeprefix("sources/") for p in paths}

for p in sorted(paths):
    if not re.fullmatch(r"sources/[^/]+/[^/]+", p):
        errors.append(f".gitmodules path not sources/<owner>/<repository>: {p}")

ls = subprocess.run(["git", "ls-files", "-s"], cwd=root, capture_output=True, text=True, check=True).stdout
pinned = {line.split("\t", 1)[1] for line in ls.splitlines() if line.startswith("160000")}
for p in sorted(paths - pinned):
    errors.append(f"no pinned commit recorded for {p}")
for p in sorted(pinned - paths):
    errors.append(f"pinned submodule missing from .gitmodules: {p}")

rows = {}
for m in re.finditer(r"^\| (\S+) \| \[([^\]]+)\]\([^)]*\) \|(.*)$", (root / "README.md").read_text(), re.M):
    date, repo, rest = m.groups()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        continue
    if repo in rows:
        errors.append(f"duplicate README row: {repo}")
    rows[repo] = rest
    if not re.search(r"\*\*[ABC]\b", rest.split("|")[-2] if rest.count("|") >= 2 else rest):
        errors.append(f"README row lacks disposition A, B or C: {repo}")

for repo in sorted(sources - rows.keys()):
    errors.append(f"no README assessment row for {repo}")
for repo in sorted(rows.keys() - sources):
    errors.append(f"README row without a submodule: {repo}")

for f in sorted((root / "intake").glob("*.md")):
    if f.name == "TEMPLATE.md":
        continue
    text = f.read_text()
    if re.search(r"\|\s*(Upstream repository|Source commit[^|]*|Reviewer)\s*\|\s*\|", text):
        errors.append(f"{f.name}: required field left empty")

if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    sys.exit(1)
print(f"OK: {len(sources)} sources, {len(rows)} assessment rows, {len(pinned)} pinned commits")

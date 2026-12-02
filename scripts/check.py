#!/usr/bin/env python3
"""Fail the build if any skill or the eval cases are malformed."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))

if not skills:
    errors.append("no skills found under skills/")

for path in skills:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append(f"{rel}: missing frontmatter")
        continue
    front = text.split("---", 2)[1]
    for key in ("name:", "description:"):
        if key not in front:
            errors.append(f"{rel}: frontmatter missing {key}")
    if "TODO" in text:
        errors.append(f"{rel}: contains TODO placeholder")

manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
for entry in manifest.get("skills", []):
    if not (ROOT / entry / "SKILL.md").exists():
        errors.append(f"plugin.json points at missing skill: {entry}")

cases = ROOT / "evals" / "cases.jsonl"
ids = set()
for i, line in enumerate(cases.read_text(encoding="utf-8").splitlines(), 1):
    if not line.strip():
        continue
    try:
        case = json.loads(line)
    except json.JSONDecodeError as exc:
        errors.append(f"cases.jsonl line {i}: {exc}")
        continue
    for key in ("id", "input", "expect", "fail"):
        if key not in case:
            errors.append(f"cases.jsonl line {i}: missing {key}")
    if case.get("id") in ids:
        errors.append(f"cases.jsonl line {i}: duplicate id {case.get('id')}")
    ids.add(case.get("id"))

for path in ROOT.rglob("*.md"):
    if ".git" in path.parts:
        continue
    if not path.read_text(encoding="utf-8").strip():
        errors.append(f"{path.relative_to(ROOT)}: empty file")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"ok: {len(skills)} skills valid, {len(ids)} eval cases")

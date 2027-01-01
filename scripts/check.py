#!/usr/bin/env python3
"""Check Coach's package and eval structure (not model performance)."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = re.compile(r"([A-Za-z][A-Za-z0-9_-]*):[ \t]*(.*)")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def read_text(path, errors):
    rel = path.relative_to(ROOT)
    try:
        # The package is local. Never follow a symlink outside the checkout.
        if path.resolve().relative_to(ROOT) != rel:
            raise ValueError("not a direct repository path")
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError, ValueError, RuntimeError) as exc:
        errors.append(f"{rel}: cannot read ({exc})")
        return None


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"non-JSON constant: {value}")


def parse_object(text, label, errors):
    try:
        obj = json.loads(
            text, object_pairs_hook=reject_duplicate_keys,
            parse_constant=reject_constant,
        )
    except (ValueError, RecursionError) as exc:
        errors.append(f"{label}: invalid JSON ({exc})")
        return None
    if not isinstance(obj, dict):
        errors.append(f"{label}: must be a JSON object")
        return None
    return obj


def read_object(path, errors):
    text = read_text(path, errors)
    return None if text is None else parse_object(text, path.relative_to(ROOT), errors)


def simple_scalar(raw):
    """Single-line string in the flat frontmatter dialect used by this repo."""
    raw = raw.strip()
    if not raw or raw.startswith(("#", "[", "{", "|", ">", "&", "*", "!", "%", "@", "`")):
        return None
    if raw[0] == '"':
        try:
            value, end = json.JSONDecoder().raw_decode(raw)
            rest = raw[end:]
            if rest and not re.fullmatch(r"[ \t]+#.*", rest):
                return None
        except ValueError:
            return None
    elif raw[0] == "'":
        match = re.fullmatch(r"('(?:[^']|'')*')(?:[ \t]+#.*)?", raw)
        if not match:
            return None
        value = match[1][1:-1].replace("''", "'")
    else:
        # Unquoted whitespace + # is an inline comment, not part of the value.
        value = re.split(r"[ \t]+#", raw, maxsplit=1)[0].strip()
        if value.casefold() in {"null", "~", "true", "false", "yes", "no", "on", "off", "-", "?", ":"}:
            return None
        if re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?", value):
            return None
        # Nested mappings/sequence entries are outside this simple dialect.
        if re.search(r":(?:\s|$)", value) or value.startswith(("- ", "? ", ": ")):
            return None
    return value if nonempty(value) else None


def check_skill(path, errors):
    rel = path.relative_to(ROOT)
    text = read_text(path, errors)
    if text is None:
        return
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        errors.append(f"{rel}: missing opening frontmatter delimiter")
        return
    try:
        close = lines.index("---", 1)
    except ValueError:
        errors.append(f"{rel}: missing closing frontmatter delimiter")
        return
    fields = {}
    description_block = None
    i = 1
    while i < close:
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = KEY.fullmatch(line)
        if not match:
            errors.append(f"{rel}: unsupported frontmatter line: {line!r}")
            continue
        key, value = match.groups()
        if key in fields:
            errors.append(f"{rel}: duplicate frontmatter key: {key}")
        fields[key] = value
        if key == "description":
            description_block = None
            if re.fullmatch(r"[>|][+-]?(?:[ \t]+#.*)?", value.strip()):
                block = []
                while i < close and (not lines[i].strip() or lines[i].startswith(" ")):
                    block.append(lines[i])
                    i += 1
                description_block = any(part.strip() for part in block)
    name = simple_scalar(fields.get("name", ""))
    if not name or not SLUG.fullmatch(name) or name != path.parent.name:
        errors.append(f"{rel}: name must match skill directory")
    if description_block is False or (description_block is None and simple_scalar(fields.get("description", "")) is None):
        errors.append(f"{rel}: description must be a nonempty string")
    if not any(line.strip() for line in lines[close + 1:]):
        errors.append(f"{rel}: empty skill body")
    if "TODO" in text:
        errors.append(f"{rel}: contains TODO placeholder")


def check_manifest(skills, errors):
    path = ROOT / ".claude-plugin" / "plugin.json"
    obj = read_object(path, errors)
    if obj is None:
        return
    name = obj.get("name")
    if not nonempty(name) or name != name.strip():
        errors.append("plugin.json: name must be a nonempty trimmed string")
    entries = obj.get("skills")
    expected = {f"./skills/{path.parent.name}" for path in skills}
    if not isinstance(entries, list) or not entries:
        errors.append("plugin.json: skills must be a nonempty array")
    else:
        seen = set()
        for entry in entries:
            if not isinstance(entry, str) or entry not in expected:
                errors.append(f"plugin.json: invalid or unknown local skill: {entry!r}")
                continue
            if entry in seen:
                errors.append(f"plugin.json: duplicate skill: {entry}")
            seen.add(entry)
        for missing in sorted(expected - seen):
            errors.append(f"plugin.json: missing skill registration: {missing}")

    market = read_object(ROOT / ".claude-plugin" / "marketplace.json", errors)
    if market is None:
        return
    plugins = market.get("plugins")
    if not isinstance(plugins, list) or not plugins or any(not isinstance(p, dict) for p in plugins):
        errors.append("marketplace.json: plugins must be a nonempty array of objects")
        return
    local = [p for p in plugins if p.get("source") == "./"]
    if len(local) != 1 or not nonempty(name) or local[0].get("name") != name:
        errors.append("marketplace.json: expected one local plugin registration matching plugin.json name")


def check_cases(errors):
    path = ROOT / "evals" / "cases.jsonl"
    text = read_text(path, errors)
    ids = set()
    if text is None:
        return ids
    rows = 0
    for i, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        rows += 1
        label = f"cases.jsonl line {i}"
        obj = parse_object(line, label, errors)
        if obj is None:
            continue
        ident = obj.get("id")
        if not nonempty(ident) or ident != ident.strip():
            errors.append(f"{label}: id must be a nonempty trimmed string")
        elif ident in ids:
            errors.append(f"{label}: duplicate id {ident}")
        else:
            ids.add(ident)
        if not nonempty(obj.get("input")):
            errors.append(f"{label}: input must be a nonempty string")
        for key in ("expect", "fail"):
            value = obj.get(key)
            if not isinstance(value, list) or not value or not all(nonempty(item) for item in value):
                errors.append(f"{label}: {key} must be a nonempty array of nonempty strings")
    if not rows:
        errors.append("cases.jsonl: no eval cases")
    return ids


def main():
    errors = []
    skills_dir = ROOT / "skills"
    skills = []
    if skills_dir.is_symlink() or not skills_dir.is_dir():
        errors.append("skills/: expected a local directory")
    else:
        for directory in sorted(skills_dir.iterdir()):
            if directory.is_symlink():
                errors.append(f"{directory.relative_to(ROOT)}: symlinks not allowed")
            elif directory.is_dir():
                path = directory / "SKILL.md"
                if path.is_file() and not path.is_symlink():
                    skills.append(path)
                else:
                    errors.append(f"{path.relative_to(ROOT)}: expected a local file")
    if not skills:
        errors.append("no skills found under skills/")
    for path in skills:
        check_skill(path, errors)
    check_manifest(skills, errors)
    ids = check_cases(errors)
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        text = read_text(path, errors)
        if text is not None and not text.strip():
            errors.append(f"{path.relative_to(ROOT)}: empty file")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok: {len(skills)} skills valid, {len(ids)} eval cases")
    return 0


if __name__ == "__main__":
    sys.exit(main())

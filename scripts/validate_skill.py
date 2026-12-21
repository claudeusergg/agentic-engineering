"""Validate a SKILL.md against the repo's authoring rules.

Checks: frontmatter present at byte 0, YAML mapping, required keys,
description <= 60 chars and ends with a period, body not empty,
and every relative reference file exists.
Stdlib only: no PyYAML needed, a small parser handles the simple keys used here.
"""
import re
import sys
from pathlib import Path

MAX_DESCRIPTION = 60
REQUIRED = ["name", "description", "version", "author", "license", "platforms"]


def split_frontmatter(text):
    if not text.startswith("---"):
        raise ValueError("file must start with '---' at byte 0")
    m = re.search(r"\n---\s*\n", text[3:])
    if not m:
        raise ValueError("frontmatter is not closed with '---'")
    front = text[3:3 + m.start()]
    body = text[3 + m.end():]
    return front, body


def parse_simple_yaml(front):
    """Parse top-level 'key: value' lines. Nested metadata is only checked for presence."""
    data = {}
    for line in front.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith(" "):
            continue
        if ":" not in line:
            raise ValueError(f"not a mapping line: {line!r}")
        key, _, value = line.partition(":")
        value = value.strip()
        if value.startswith(('"', "'")) and len(value) >= 2 and value[0] == value[-1]:
            value = value[1:-1]
        data[key.strip()] = value
    return data


def validate(path):
    errors = []
    text = Path(path).read_text(encoding="utf-8")
    try:
        front, body = split_frontmatter(text)
    except ValueError as e:
        return [str(e)]
    data = parse_simple_yaml(front)
    for key in REQUIRED:
        if key not in data or not data[key]:
            errors.append(f"missing or empty '{key}'")
    if "metadata:" not in front:
        errors.append("missing metadata block")
    desc = data.get("description", "")
    if len(desc) > MAX_DESCRIPTION:
        errors.append(f"description is {len(desc)} chars (limit {MAX_DESCRIPTION})")
    if desc and not desc.endswith("."):
        errors.append("description must end with a period")
    if not body.strip():
        errors.append("body is empty")
    base = Path(path).parent
    for ref in re.findall(r"`((?:references|templates|scripts|assets)/[^`]+)`", body):
        if not (base / ref).exists():
            errors.append(f"referenced file missing: {ref}")
    return errors


def main(argv):
    target = Path(argv[1] if len(argv) > 1 else "skills")
    files = [target] if target.is_file() else sorted(target.rglob("SKILL.md"))
    if not files:
        print("no SKILL.md files found")
        return 1
    failed = 0
    for f in files:
        errs = validate(f)
        if errs:
            failed += 1
            print(f"FAIL {f}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"OK   {f}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

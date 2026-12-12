#!/usr/bin/env python3
"""Schema and lint validator for SKILL.md agent skill bundles."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from textwrap import dedent

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
H1_RE = re.compile(r"^#\s+\S+", re.MULTILINE)
ABS_HOME_RE = re.compile(r"(?:/home/[a-zA-Z0-9._-]+|/Users/[a-zA-Z0-9._-]+)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("Missing YAML frontmatter block (--- ... ---)")
    meta: dict[str, str] = {}
    first_line: dict[str, int] = {}
    for lineno, raw_line in enumerate(dedent(match.group(1)).splitlines(), start=2):
        line = raw_line.strip()
        # Only the root mapping describes the skill. Ignore nested metadata.
        if not line or line.startswith("#") or raw_line[0].isspace():
            continue
        if ":" not in line:
            raise ValueError(f"Malformed frontmatter on line {lineno}")
        key, val = line.split(":", 1)
        key = key.strip()
        if len(key) >= 2 and key[0] in "\"'" and key[0] == key[-1]:
            key = key[1:-1]
        if not key:
            raise ValueError(f"Empty frontmatter key on line {lineno}")
        if key in first_line:
            raise ValueError(f"duplicate key {key!r} on line {lineno} (first on line {first_line[key]})")
        first_line[key] = lineno
        meta[key] = val.strip().strip("\"'")
    body = text[match.end():]
    return meta, body


def validate_skill_dir(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    try:
        meta, body = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"]

    name = meta.get("name", "")
    desc = meta.get("description", "")

    if not name:
        errors.append(f"{skill_dir.name}: frontmatter missing 'name'")
    elif not NAME_RE.match(name):
        errors.append(f"{skill_dir.name}: invalid skill name {name!r}")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter name {name!r} != directory name {skill_dir.name!r}")

    if not desc or len(desc) < 20:
        errors.append(f"{skill_dir.name}: frontmatter 'description' must be at least 20 characters")

    if not H1_RE.search(body):
        errors.append(f"{skill_dir.name}: body missing top-level '# Heading'")

    if ABS_HOME_RE.search(text):
        errors.append(f"{skill_dir.name}: contains hardcoded local home path (/home/... or /Users/...)")

    return errors


def validate_skills_root(skills_root: Path) -> tuple[int, list[str]]:
    if not skills_root.is_dir():
        return 0, [f"Skills directory not found: {skills_root}"]
    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        return 0, [f"No skill directories found in {skills_root}"]

    all_errors: list[str] = []
    for d in skill_dirs:
        all_errors.extend(validate_skill_dir(d))
    return len(skill_dirs), all_errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate SKILL.md files under a skills directory.")
    parser.add_argument("skills_dir", nargs="?", default="skills", help="Path to skills directory (default: skills)")
    args = parser.parse_args()

    count, errors = validate_skills_root(Path(args.skills_dir))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: validated {count} skills with 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())

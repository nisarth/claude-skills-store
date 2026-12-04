#!/usr/bin/env python3
"""Validate all SKILL.md files in the repository."""

import os
import sys
import re
from pathlib import Path

SKILLS_DIR = Path(__file__).parent.parent / "skills"
ERRORS = []
WARNINGS = []
STATS = {"total": 0, "valid": 0, "categories": 0}


def parse_frontmatter(content: str) -> dict | None:
    """Extract YAML frontmatter from markdown content."""
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if not match:
        return None

    frontmatter = {}
    last_key = None
    for line in match.group(1).strip().split("\n"):
        if line[:1] in (" ", "\t") and last_key:
            # Continuation line of a multi-line (block or folded) YAML value.
            frontmatter[last_key] = (frontmatter[last_key] + " " + line.strip()).strip()
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip().strip("'\"")
            if value in ("|", ">", "|-", ">-"):
                value = ""
            if key:
                frontmatter[key] = value
                last_key = key
    return {k: v for k, v in frontmatter.items() if v}


def validate_skill(skill_path: Path, category: str, skill_name: str):
    """Validate a single SKILL.md file."""
    STATS["total"] += 1

    try:
        content = skill_path.read_text(encoding="utf-8")
    except Exception as e:
        ERRORS.append(f"{category}/{skill_name}: Cannot read file: {e}")
        return

    # Check frontmatter exists
    fm = parse_frontmatter(content)
    if fm is None:
        ERRORS.append(f"{category}/{skill_name}: Missing YAML frontmatter (---)")
        return

    # Check required fields
    if "name" not in fm:
        ERRORS.append(f"{category}/{skill_name}: Missing 'name' in frontmatter")
    elif fm["name"] != skill_name:
        WARNINGS.append(
            f"{category}/{skill_name}: name '{fm['name']}' doesn't match directory '{skill_name}'"
        )

    if "description" not in fm:
        ERRORS.append(f"{category}/{skill_name}: Missing 'description' in frontmatter")
    elif len(fm.get("description", "")) < 20:
        WARNINGS.append(f"{category}/{skill_name}: Description is very short (< 20 chars)")

    # Check body has content
    body_match = re.search(r"^---\s*\n.*?\n---\s*\n(.+)", content, re.DOTALL)
    if not body_match or len(body_match.group(1).strip()) < 50:
        WARNINGS.append(f"{category}/{skill_name}: Body content is very short")

    # Check for markdown headers
    if "## " not in content and "# " not in content.split("---", 2)[-1]:
        WARNINGS.append(f"{category}/{skill_name}: No markdown headers found in body")

    STATS["valid"] += 1


def main():
    if not SKILLS_DIR.exists():
        print(f"ERROR: Skills directory not found: {SKILLS_DIR}")
        sys.exit(1)

    print("Validating Claude Skills Store...")
    print(f"Skills directory: {SKILLS_DIR}")
    print()

    for category_dir in sorted(SKILLS_DIR.iterdir()):
        if not category_dir.is_dir():
            continue

        STATS["categories"] += 1
        category = category_dir.name

        for skill_dir in sorted(category_dir.iterdir()):
            if not skill_dir.is_dir():
                continue

            skill_file = skill_dir / "SKILL.md"
            if not skill_file.exists():
                WARNINGS.append(f"{category}/{skill_dir.name}: Directory exists but no SKILL.md")
                continue

            validate_skill(skill_file, category, skill_dir.name)

    # Print results
    print(f"Categories: {STATS['categories']}")
    print(f"Skills found: {STATS['total']}")
    print(f"Valid: {STATS['valid']}")
    print()

    if WARNINGS:
        print(f"WARNINGS ({len(WARNINGS)}):")
        for w in WARNINGS:
            print(f"  - {w}")
        print()

    if ERRORS:
        print(f"ERRORS ({len(ERRORS)}):")
        for e in ERRORS:
            print(f"  - {e}")
        print()
        sys.exit(1)

    print("All skills passed validation!")


if __name__ == "__main__":
    main()

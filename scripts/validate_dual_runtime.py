#!/usr/bin/env python3
"""Validate Claude/Codex dual-runtime skill wiring."""

from __future__ import annotations

import sys
from pathlib import Path

from generate_codex_wrappers import (
    CODEX_SKILLS,
    REPO_ROOT,
    canonical_skill_dirs,
    extract_frontmatter,
    render_wrapper,
)


CANONICAL_REQUIRED_KEYS = {
    "name",
    "description",
    "version",
    "skill-type",
    "argument-hint",
    "allowed-tools",
    "input",
    "output",
    "acceptance-criteria",
}


def rel(path: Path) -> str:
    return str(path.relative_to(REPO_ROOT))


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    try:
        canonical_dirs = canonical_skill_dirs()
    except Exception as exc:  # noqa: BLE001 - produce a concise CLI failure
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    canonical_names: set[str] = set()

    for skill_dir in canonical_dirs:
        skill_file = skill_dir / "SKILL.md"
        try:
            metadata = extract_frontmatter(skill_file)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel(skill_file)}: invalid frontmatter: {exc}")
            continue

        name = metadata.get("name")
        description = metadata.get("description")

        if not name:
            errors.append(f"{rel(skill_file)}: missing name")
            continue
        if name != skill_dir.name:
            errors.append(f"{rel(skill_file)}: name '{name}' does not match directory '{skill_dir.name}'")
        if not description:
            errors.append(f"{rel(skill_file)}: missing description")

        missing = sorted(CANONICAL_REQUIRED_KEYS - metadata.keys())
        if missing:
            errors.append(f"{rel(skill_file)}: missing canonical keys: {', '.join(missing)}")

        canonical_names.add(name)

        wrapper_file = CODEX_SKILLS / name / "SKILL.md"
        if not wrapper_file.exists():
            errors.append(f"{rel(wrapper_file)}: missing Codex wrapper")
            continue

        expected = render_wrapper(name, description or "")
        actual = wrapper_file.read_text(encoding="utf-8")
        if actual != expected:
            errors.append(f"{rel(wrapper_file)}: wrapper is out of sync with canonical skill")

        if f".claude/skills/{name}/SKILL.md" not in actual:
            errors.append(f"{rel(wrapper_file)}: wrapper does not point to canonical skill")

    wrapper_files = sorted(CODEX_SKILLS.glob("*/SKILL.md")) if CODEX_SKILLS.exists() else []
    wrapper_names = {path.parent.name for path in wrapper_files}

    for stale in sorted(wrapper_names - canonical_names):
        errors.append(f"{rel(CODEX_SKILLS / stale / 'SKILL.md')}: stale wrapper without canonical skill")

    for expected_file in ["README.md", "CLAUDE.md", "AGENTS.md", "SKILL-SPEC-SCHEMA.md"]:
        if not (REPO_ROOT / expected_file).is_file():
            warnings.append(f"{expected_file}: recommended documentation file not found")

    print("Dual runtime validation")
    print(f"- Canonical Claude skills: {len(canonical_names)}")
    print(f"- Codex wrappers: {len(wrapper_names)}")

    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"- {warning}")

    if errors:
        print("\nErrors:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("- Status: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

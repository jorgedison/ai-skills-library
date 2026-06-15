#!/usr/bin/env python3
"""Generate Codex skill wrappers from canonical Claude skills."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
CLAUDE_SKILLS = REPO_ROOT / ".claude" / "skills"
CODEX_SKILLS = REPO_ROOT / ".agents" / "skills"


def extract_frontmatter(skill_file: Path) -> dict[str, str]:
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{skill_file} does not start with YAML frontmatter")

    try:
        frontmatter = text.split("---\n", 2)[1]
    except IndexError as exc:
        raise ValueError(f"{skill_file} has invalid YAML frontmatter") from exc

    values: dict[str, str] = {}
    for line in frontmatter.splitlines():
        if ":" not in line or line.startswith(" "):
            continue
        key, raw_value = line.split(":", 1)
        value = raw_value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        values[key.strip()] = value

    return values


def render_wrapper(name: str, description: str) -> str:
    canonical_path = f".claude/skills/{name}/SKILL.md"
    description_for_codex = (
        f"{description}. Use when Codex should run the enterprise engineering "
        f"workflow defined in {canonical_path}."
    )

    return f"""---
name: {json.dumps(name, ensure_ascii=False)}
description: {json.dumps(description_for_codex, ensure_ascii=False)}
---

# {name} para Codex

Esta skill de Codex delega en la definición canónica usada por Claude.

Archivo canónico: `{canonical_path}`

Al usar esta skill:

1. Lee el archivo canónico antes de responder.
2. Aplica sus instrucciones, contrato `input`, contrato `output` y `acceptance-criteria`.
3. Interpreta `$ARGUMENTS` como el texto del usuario, archivos mencionados, selección del IDE o contexto explícito disponible en Codex.
4. Ignora `allowed-tools` como mecanismo de permisos de Claude; usa los permisos activos de Codex y solicita aprobación cuando corresponda.
5. Responde en español y conserva el formato exigido por la skill canónica.

No edites este wrapper manualmente. Regenera los wrappers con:

```bash
python3 scripts/generate_codex_wrappers.py
```
"""


def canonical_skill_dirs() -> list[Path]:
    if not CLAUDE_SKILLS.exists():
        raise FileNotFoundError(f"Canonical skills directory not found: {CLAUDE_SKILLS}")
    return sorted(path for path in CLAUDE_SKILLS.iterdir() if (path / "SKILL.md").is_file())


def generate(*, check: bool) -> int:
    expected: dict[Path, str] = {}

    for skill_dir in canonical_skill_dirs():
        metadata = extract_frontmatter(skill_dir / "SKILL.md")
        name = metadata.get("name")
        description = metadata.get("description")

        if not name or not description:
            raise ValueError(f"{skill_dir / 'SKILL.md'} must define name and description")
        if name != skill_dir.name:
            raise ValueError(f"{skill_dir / 'SKILL.md'} name does not match directory: {name}")

        target = CODEX_SKILLS / name / "SKILL.md"
        expected[target] = render_wrapper(name, description)

    existing = sorted(CODEX_SKILLS.glob("*/SKILL.md")) if CODEX_SKILLS.exists() else []
    stale = [path.parent for path in existing if path not in expected]

    if check:
        changed = [path for path, content in expected.items() if not path.exists() or path.read_text(encoding="utf-8") != content]
        if changed or stale:
            for path in changed:
                print(f"out of date: {path.relative_to(REPO_ROOT)}", file=sys.stderr)
            for path in stale:
                print(f"stale wrapper: {path.relative_to(REPO_ROOT)}", file=sys.stderr)
            return 1
        print(f"Codex wrappers are up to date: {len(expected)}")
        return 0

    CODEX_SKILLS.mkdir(parents=True, exist_ok=True)
    for path in stale:
        shutil.rmtree(path)

    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    print(f"Generated Codex wrappers: {len(expected)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify wrappers without writing files")
    args = parser.parse_args()
    return generate(check=args.check)


if __name__ == "__main__":
    raise SystemExit(main())

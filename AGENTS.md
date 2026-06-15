# AGENTS.md

## Repository Purpose

This repository is a dual-runtime skills library for enterprise software engineering teams.

Use it with:

- Claude Code through `.claude/skills/<skill-name>/SKILL.md`
- Codex through `.agents/skills/<skill-name>/SKILL.md`

## Source Of Truth

Treat `.claude/skills/` as the canonical source. Each canonical skill includes the full prompt, SDD contract, input/output sections, and acceptance criteria.

Treat `.agents/skills/` as generated Codex wrappers. Do not edit these wrappers manually.

Use `guia-maestra-agentes-ia.md` and `guia-empresarial-agentes-ia.md` as the primary documentation for runtime-neutral guidance. Treat `claude-code-guia-maestra.md` and `claude-code-guia-empresarial.md` as Claude Code-specific historical references.

## Change Workflow

When adding or modifying a skill:

1. Edit only `.claude/skills/<skill-name>/SKILL.md`.
2. Keep `name` equal to the skill directory name.
3. Preserve Spanish output requirements and numbered sections.
4. Regenerate Codex wrappers:

   ```bash
   python3 scripts/generate_codex_wrappers.py
   ```

5. Verify wrappers are synchronized:

   ```bash
   python3 scripts/generate_codex_wrappers.py --check
   ```

## Runtime Usage

For Claude Code, users invoke skills as slash commands:

```text
/dev-code-review @"src/MiServicio.cs"
```

For Codex, users invoke skills through `/skills` or by mentioning the skill:

```text
$dev-code-review revisa src/MiServicio.cs
```

## Maintenance Notes

- Do not create a second independent copy of a skill body under `.agents/skills/`.
- Keep Claude-specific fields such as `allowed-tools` in canonical skills; Codex wrappers explain how to interpret them under Codex permissions.
- If a generated Codex wrapper looks stale, regenerate instead of patching it.
- When updating onboarding or enterprise guidance, update the neutral `guia-*-agentes-ia.md` files first.

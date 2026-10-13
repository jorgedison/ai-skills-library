# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repository Is

This is a **dual-runtime AI skills library** — a collection of 129 reusable AI-powered skills for enterprise engineering teams. The canonical skills are authored for Claude Code in `.claude/skills/`, and Codex-compatible wrappers are generated in `.agents/skills/`.

The primary tech stack this library targets: `.NET` · `Vue.js` · `Azure DevOps` · `AWS (CloudFormation, EKS, Lambda, RDS, DynamoDB, EC2)` · `SQL Server` · `SonarCloud` · `Snyk` · `Wazuh` · `Zabbix`

---

## Skills Architecture

Canonical skills live in `.claude/skills/` and are invoked via `/skill-name` in Claude Code. Each skill is a directory containing a single `SKILL.md` file.

Codex wrappers live in `.agents/skills/`. Do not edit them manually; regenerate them from the canonical Claude skills with:

```bash
python3 scripts/generate_codex_wrappers.py
python3 scripts/generate_codex_wrappers.py --check
```

### SKILL.md Structure

```yaml
---
name: skill-name
description: One-line description used for skill discovery
argument-hint: "<what to pass as argument>"
allowed-tools:
  - Read
  - Bash
  - Grep
  - Glob
---

[Prompt body — the instructions Claude follows when the skill is invoked]
```

- `allowed-tools` restricts which tools the skill can use.
- `argument-hint` appears in autocomplete when typing the slash command.
- The prompt body defines the output format and analysis methodology.

### Skill Categories

All 129 canonical skills use a flat layout at `.claude/skills/<skill-name>/SKILL.md`. This is the source of truth for Claude Code, Codex wrappers, and any orchestrator.

| Prefix | Role | Count | Scope |
|--------|------|-------|-------|
| `arch-` | Arquitecto | 15 | Architecture decisions, patterns, API contracts, compliance |
| `ba-` | Business Analyst | 16 | Process docs, user stories, PBIs, UAT scenarios |
| `dba-` | DBA | 20 | SQL Server, RDS, EF Core migrations, query optimization |
| `dev-` | Desarrollador | 15 | .NET code gen/review, unit tests, bug analysis, tech docs |
| `net-` | Analista de Redes | 12 | Connectivity, VLANs, firewall, failover, ISP coordination (GTD), quality metrics |
| `ops-` | DevOps | 16 | AWS, CloudFormation, EKS, Azure DevOps pipelines |
| `qa-` | QA | 15 | Test cases, coverage, UAT guides, quality metrics |
| `sec-` | Seguridad | 16 | OWASP, SonarCloud, Snyk, Wazuh, NIST |
| `doc-` | Documentación | 4 | Executive document analysis, user manuals, functional specs, NFR specs |

### Skills by SDLC Phase

- **Pre-Sprint** — impact analysis, threat modeling, architecture advisory, story generation
- **Desarrollo** — code generation, IaC authoring, query optimization, unit tests
- **Pull Request** — code review, pipeline review, security review, DB checklist
- **Pre-Deploy** — deployment checklist, migration risk, observability config, UAT guide
- **Post-Deploy** — log analysis, consistency validation, regression analysis, schema drift
- **Operación** — incident RCA, cost optimization, slow query analysis, process documentation

---

## Reference Documentation

All root-level `.md` files are guides in Spanish for internal enterprise adoption:

| File | Purpose |
|------|---------|
| `guia-maestra-agentes-ia.md` | Runtime-neutral master guide for Claude Code and Codex. |
| `guia-empresarial-agentes-ia.md` | Runtime-neutral enterprise adoption guide by role, SDLC phase, and governance. |
| `SKILL-SPEC-SCHEMA.md` | SDD contract schema for skill frontmatter, input, output, and acceptance criteria. |
| `skills-catalog.html` | Visual HTML catalog of skills (open in browser). |
| `AGENTS.md` | Codex project instructions for maintaining the dual Claude/Codex layout. |
| `claude-code-guia-maestra.md` | Historical Claude Code-specific reference guide. |
| `claude-code-guia-empresarial.md` | Historical Claude Code-specific enterprise guide. |

---

## Creating or Modifying Skills

1. Create `.claude/skills/<skill-name>/SKILL.md` (flat layout).
2. The `name` field must match the directory name and the slash command users will type.
3. The prompt body should define: output format (headers, tables), methodology (OWASP, STRIDE, DREAD, etc.), and what to do with `$ARGUMENTS`.
4. New skills must include the SDD contract fields (`version`, `skill-type`, `input`, `output`, `acceptance-criteria`). See `SKILL-SPEC-SCHEMA.md` for the full schema and examples.
5. Regenerate Codex wrappers with `python3 scripts/generate_codex_wrappers.py`.

### Skill Input Patterns

Skills accept three types of input via `$ARGUMENTS`:
- **File reference** — `@"path/to/file.ext"` (document, YAML, SQL, code file)
- **Inline text** — PBI title/description, error message, query text pasted directly
- **Identifiers** — PBI numbers, case numbers, service names

---

## Key Conventions

- All skills output in **Spanish** (the target audience is Spanish-speaking engineering teams).
- Output format is always structured: numbered sections, markdown tables, severity ratings.
- Severity scales used: `Crítica / Alta / Media / Baja` or `🔴 / 🟠 / 🟡 / 🔵`.
- Security skills reference **CWE IDs**, **OWASP Top 10 2021**, and applicable standards (ISO 27001, NIST CSF, GDPR).
- DBA skills reference **SQL Server / RDS AWS** as the primary database engine.
- DevOps skills assume **AWS + Azure DevOps Pipelines** as the CI/CD and cloud stack.

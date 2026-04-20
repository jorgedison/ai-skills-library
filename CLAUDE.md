# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repository Is

This is a **Claude Code skills library** — a collection of 125 reusable AI-powered slash commands (skills) for enterprise engineering teams. It also contains reference documentation (guides in Spanish) for Claude Code adoption across all engineering roles.

The primary tech stack this library targets: `.NET` · `Vue.js` · `Azure DevOps` · `AWS (CloudFormation, EKS, Lambda, RDS, DynamoDB, EC2)` · `SQL Server` · `SonarCloud` · `Snyk` · `Wazuh` · `Zabbix`

---

## Skills Architecture

Skills live in `.claude/skills/` and are invoked via `/skill-name` in Claude Code. Each skill is a directory containing a single `SKILL.md` file.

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

All 113 skills use a flat layout at `.claude/skills/<skill-name>/SKILL.md`. This is the canonical path used by the orchestrator. Some older skills also have a nested copy at `.claude/skills/<skill-name>/<inner-name>/SKILL.md`.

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
| `claude-code-guia-maestra.md` | Master guide: concepts, workflow, commands, skills, MCP, prompting. |
| `claude-code-guia-empresarial.md` | Enterprise guide per team role with ready-to-use prompts. |
| `arquitecto-ai-capacidades.md` | Architect AI capabilities catalog across 6 SDLC phases. |
| `dev-ai-capacidades.md` | Developer AI capabilities catalog across 6 SDLC phases. |
| `dba-ai-capacidades.md` | DBA AI capabilities catalog across 6 SDLC phases. |
| `devops-ai-capacidades.md` | DevOps AI capabilities catalog across 6 SDLC phases. |
| `qa-ai-capacidades.md` | QA AI capabilities catalog across 6 SDLC phases. |
| `security-ai-capacidades.md` | Security analyst AI capabilities catalog across 6 SDLC phases. |
| `skills-catalog.html` | Visual HTML catalog of all skills (open in browser). |
| `ORCHESTRATOR_README.md` | Full orchestrator usage guide. |

---

## Creating or Modifying Skills

1. Create `.claude/skills/<skill-name>/SKILL.md` (flat layout).
2. The `name` field must match the directory name and the slash command users will type.
3. The prompt body should define: output format (headers, tables), methodology (OWASP, STRIDE, DREAD, etc.), and what to do with `$ARGUMENTS`.
4. New skills must include the SDD contract fields (`version`, `skill-type`, `input`, `output`, `acceptance-criteria`). See `SKILL-SPEC-SCHEMA.md` for the full schema and examples.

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

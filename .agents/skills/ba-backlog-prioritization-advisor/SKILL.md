---
name: "ba-backlog-prioritization-advisor"
description: "Sugiere priorización del backlog basada en valor de negocio, dependencias técnicas e impacto para optimizar el orden de desarrollo. Use when Codex should run the enterprise engineering workflow defined in .claude/skills/ba-backlog-prioritization-advisor/SKILL.md."
---

# ba-backlog-prioritization-advisor para Codex

Esta skill de Codex delega en la definición canónica usada por Claude.

Archivo canónico: `.claude/skills/ba-backlog-prioritization-advisor/SKILL.md`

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

---
name: "qa-quality-metrics-reporter"
description: "Genera reportes formales de métricas de calidad con bugs, cobertura y tendencias por release. Use when Codex should run the enterprise engineering workflow defined in .claude/skills/qa-quality-metrics-reporter/SKILL.md."
---

# qa-quality-metrics-reporter para Codex

Esta skill de Codex delega en la definición canónica usada por Claude.

Archivo canónico: `.claude/skills/qa-quality-metrics-reporter/SKILL.md`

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

---
name: "sec-security-impact-analyzer"
description: "Analiza un PBI e identifica riesgos de seguridad, clasificación de datos y controles requeridos antes del sprint. Use when Codex should run the enterprise engineering workflow defined in .claude/skills/sec-security-impact-analyzer/SKILL.md."
---

# sec-security-impact-analyzer para Codex

Esta skill de Codex delega en la definición canónica usada por Claude.

Archivo canónico: `.claude/skills/sec-security-impact-analyzer/SKILL.md`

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

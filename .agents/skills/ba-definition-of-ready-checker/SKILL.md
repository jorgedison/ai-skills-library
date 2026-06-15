---
name: "ba-definition-of-ready-checker"
description: "Evalúa si los PBIs cumplen la Definition of Ready y detecta información faltante antes de comprometer al sprint. Use when Codex should run the enterprise engineering workflow defined in .claude/skills/ba-definition-of-ready-checker/SKILL.md."
---

# ba-definition-of-ready-checker para Codex

Esta skill de Codex delega en la definición canónica usada por Claude.

Archivo canónico: `.claude/skills/ba-definition-of-ready-checker/SKILL.md`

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

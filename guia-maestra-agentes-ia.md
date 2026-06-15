---
title: "Agentes IA para Ingeniería: Guía Maestra"
subtitle: "Uso homologado con Claude Code y Codex"
version: "1.0"
date: "2026-06"
stack: [".NET", "Vue.js", "Azure DevOps", "AWS", "SQL Server", "SonarCloud", "Snyk", "Wazuh", "Zabbix"]
runtime: ["Claude Code", "Codex"]
---

# Agentes IA para Ingeniería: Guía Maestra

Esta guía es la referencia principal del repositorio para usar skills de ingeniería con Claude Code y Codex sin duplicar procesos.

El principio central es simple: **un solo contrato de trabajo, dos runtimes compatibles**.

- Claude Code usa las skills canónicas en `.claude/skills/`.
- Codex usa wrappers generados en `.agents/skills/`.
- El contenido funcional de cada skill vive en `.claude/skills/<skill-name>/SKILL.md`.

---

## 1. Modelo Homologado

| Concepto | Claude Code | Codex | Convención del repo |
|----------|-------------|-------|---------------------|
| Instrucciones de proyecto | `CLAUDE.md` | `AGENTS.md` | Mantener ambos sincronizados en intención |
| Skills de repositorio | `.claude/skills/` | `.agents/skills/` | `.claude/skills/` es la fuente canónica |
| Invocación de skill | `/skill-name` | `$skill-name` o `/skills` | Usar el mismo nombre de skill |
| Contrato de salida | Frontmatter SDD | Delegado por wrapper | Validar contra `SKILL-SPEC-SCHEMA.md` |
| Permisos | `allowed-tools` en skill | Sandbox y approvals de Codex | No asumir equivalencia exacta |
| Regeneración | No aplica | `scripts/generate_codex_wrappers.py` | Ejecutar tras modificar skills |

---

## 2. Arquitectura del Repositorio

```text
.
├── .claude/skills/              # Fuente canónica de skills
│   └── <skill-name>/SKILL.md
├── .agents/skills/              # Wrappers generados para Codex
│   └── <skill-name>/SKILL.md
├── CLAUDE.md                    # Instrucciones para Claude Code
├── AGENTS.md                    # Instrucciones para Codex
├── SKILL-SPEC-SCHEMA.md         # Contrato SDD de skills
├── scripts/
│   └── generate_codex_wrappers.py
├── guia-maestra-agentes-ia.md
└── guia-empresarial-agentes-ia.md
```

Regla de mantenimiento:

1. Editar la skill en `.claude/skills/<skill-name>/SKILL.md`.
2. Regenerar wrappers Codex.
3. Validar sincronización.

```bash
python3 scripts/generate_codex_wrappers.py
python3 scripts/generate_codex_wrappers.py --check
```

---

## 3. Flujo de Trabajo Recomendado

El flujo aplica igual para Claude Code y Codex:

```text
INVESTIGAR -> PLANIFICAR -> EJECUTAR -> VALIDAR -> DOCUMENTAR -> CERRAR
```

### 1. Investigar

- Leer los archivos relevantes antes de proponer cambios.
- Identificar dependencias, riesgos y contexto faltante.
- Distinguir hechos observados de supuestos.

### 2. Planificar

- Proponer pasos verificables.
- Separar cambios de código, documentación, configuración y pruebas.
- Pedir aprobación si el cambio afecta producción, credenciales o acciones destructivas.

### 3. Ejecutar

- Mantener cambios acotados al objetivo.
- Respetar patrones existentes del repositorio.
- No duplicar una skill entre Claude y Codex.

### 4. Validar

- Ejecutar validadores disponibles.
- Para skills, validar contratos y wrappers.
- Reportar cualquier prueba que no se pudo ejecutar.

### 5. Documentar

- Actualizar README, guías o instrucciones persistentes si cambia el modo de uso.
- Mantener ejemplos para ambos runtimes cuando aplique.

### 6. Cerrar

- Resumir cambios.
- Indicar comandos ejecutados.
- Dejar próximos pasos concretos si queda deuda conocida.

---

## 4. Uso de Skills

### Claude Code

```text
/dev-code-review @"src/MiServicio.cs"
/sec-threat-modeling-assistant @"especificacion.md"
/qa-test-case-generator @"historia-usuario.md"
```

### Codex

```text
$dev-code-review revisa src/MiServicio.cs
$sec-threat-modeling-assistant usa especificacion.md
$qa-test-case-generator genera casos para historia-usuario.md
```

En Codex también se puede usar `/skills` para seleccionar una skill desde el menú.

---

## 5. Contrato de Skill

Cada skill canónica debe tener:

- `name`
- `description`
- `version`
- `skill-type`
- `argument-hint`
- `allowed-tools`
- `input`
- `output`
- `acceptance-criteria`

El contrato completo está definido en `SKILL-SPEC-SCHEMA.md`.

Reglas importantes:

- `name` debe coincidir con el nombre del directorio.
- `output.sections[].heading` debe coincidir con los encabezados que la skill realmente produce.
- La salida debe estar en español.
- Las secciones numeradas deben mantenerse consistentes.
- Los hallazgos deben incluir evidencia cuando el análisis depende de archivos, líneas, logs o configuraciones.

---

## 6. Permisos y Seguridad

No asumir que los permisos de Claude y Codex son equivalentes.

| Riesgo | Regla |
|--------|-------|
| Comandos destructivos | Requieren aprobación explícita |
| Secretos o credenciales | No pegarlos en prompts ni commitearlos |
| Acceso a producción | Solo con flujo aprobado y alcance restringido |
| MCP o conectores externos | Usar solo fuentes autorizadas |
| Cambios de seguridad | Revisión humana obligatoria |
| Cambios de base de datos | Revisión DBA obligatoria |

`allowed-tools` se mantiene en las skills canónicas porque es útil para Claude Code y como documentación de intención. En Codex, los permisos efectivos dependen del sandbox, approvals, configuración y conectores disponibles.

---

## 7. Patrones de Prompting

### Análisis sin cambios

```text
Usa $dev-code-review para revisar src/MiServicio.cs.
No modifiques archivos. Entrega hallazgos con severidad, evidencia y corrección sugerida.
```

### Generación controlada

```text
Usa $qa-test-case-generator para generar casos de prueba del PBI adjunto.
Mantén el formato de salida de la skill y marca supuestos explícitamente.
```

### Ejecución con validación

```text
Usa $ops-pipeline-review para revisar azure-pipelines.yml.
Si propones cambios, indica primero el riesgo y luego valida sintaxis cuando sea posible.
```

---

## 8. Cuándo Usar Chat, Agente o Skill

| Necesidad | Mejor opción |
|----------|--------------|
| Pregunta conceptual breve | Chat normal |
| Revisión de archivos reales | Agente en repo |
| Proceso repetible por rol | Skill |
| Flujo con sistemas externos | Agente + MCP/conector autorizado |
| Estándar compartido por equipo | Skill versionada en git |
| Regla persistente de repo | `CLAUDE.md` y `AGENTS.md` |

---

## 9. Checklist de Calidad

Antes de considerar una tarea terminada:

- [ ] La skill usada corresponde al objetivo.
- [ ] Los archivos relevantes fueron leídos.
- [ ] La salida sigue el contrato de la skill.
- [ ] Los supuestos están marcados.
- [ ] Las recomendaciones tienen acción concreta.
- [ ] Las pruebas o validaciones fueron ejecutadas cuando aplicaba.
- [ ] Los wrappers Codex están sincronizados si cambió una skill.

---

## 10. Comandos de Mantenimiento

```bash
# Contar skills canónicas Claude
find .claude/skills -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l

# Contar wrappers Codex
find .agents/skills -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l

# Regenerar wrappers Codex
python3 scripts/generate_codex_wrappers.py

# Verificar wrappers Codex
python3 scripts/generate_codex_wrappers.py --check
```

---

## 11. Relación con Guías Específicas

Las guías históricas `claude-code-guia-maestra.md` y `claude-code-guia-empresarial.md` se conservan como referencia específica de Claude Code.

Para onboarding actual, gobierno de skills y operación multiplataforma, usar esta guía y `guia-empresarial-agentes-ia.md`.

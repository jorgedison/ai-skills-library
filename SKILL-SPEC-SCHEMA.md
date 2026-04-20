# SKILL-SPEC-SCHEMA.md

Schema SDD (Spec-Driven Development) para los archivos SKILL.md de esta librería.

Agregar estos campos al frontmatter de cada skill crea un contrato formal y machine-readable que:
- Documenta qué espera cada skill (**input**) y qué garantiza producir (**output**)
- Permite al orquestador validar outputs antes de pasar contexto al siguiente skill
- Cierra los gaps del AI Usage Model: **Output Contract** y **Contexto**

---

## Campos nuevos

Los campos actuales (`name`, `description`, `argument-hint`, `allowed-tools`) no cambian.
Se agregan los siguientes campos al frontmatter YAML:

---

### `version`

Versión del contrato del skill. Comenzar en `"1.0"` al migrar.

| Cambio | Acción |
|--------|--------|
| Modificar `acceptance-criteria` | Incrementar minor → `1.1` |
| Modificar estructura de `output.sections` | Incrementar major → `2.0` |

```yaml
version: "1.0"
```

---

### `skill-type`

Clasifica el propósito del skill. Determina el patrón de input/output esperado.

| Valor | Descripción | Ejemplos |
|-------|-------------|---------|
| `analysis` | Recibe un artefacto y produce un reporte estructurado | `dev-code-review`, `dba-migration-risk-analyzer`, `ops-log-analyzer` |
| `generation` | Produce un nuevo artefacto a partir de una especificación | `ba-pbi-user-story-generator`, `ops-deployment-checklist`, `qa-test-case-generator` |
| `advisory` | Recibe contexto y produce recomendaciones con justificación y trade-offs | `arch-solution-advisor`, `ops-architecture-advisor` |

```yaml
skill-type: analysis
```

---

### `input`

Contrato de entrada. Define qué tipos de input acepta el skill y si son obligatorios.

```yaml
input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .diff]
      description: "Código fuente o diff del PR"
    - type: text
      description: "Fragmento de código pegado directamente"
  required: true
```

**Valores válidos para `type`:**

| Tipo | Descripción | Ejemplo de uso |
|------|-------------|----------------|
| `file` | Archivo referenciado con `@"ruta"` | `@"src/MiServicio.cs"` |
| `text` | Texto inline: error, query SQL, descripción | Pegar stack trace directamente |
| `identifier` | ID, nombre de servicio, número de PBI/caso | `PBI-142`, `api-gateway` |

**Extensiones comunes por rol:**

| Rol | Formatos frecuentes |
|-----|---------------------|
| `dev-` | `.cs`, `.ts`, `.vue`, `.diff`, `.md` |
| `dba-` | `.sql`, `.cs` (EF migrations) |
| `sec-` | `.cs`, `.ts`, `.yaml`, `.json`, `.log` |
| `ops-` | `.yaml`, `.json`, `.log`, `.txt` |
| `ba-` | `.md`, `.docx`, `.txt` |
| `qa-` | `.md`, `.txt` |
| `arch-` | `.md`, `.cs`, `.yaml` |
| `net-` | `.txt`, `.md`, `.cfg` |

---

### `output`

Contrato de salida. Define exactamente qué secciones debe contener la respuesta del skill.

```yaml
output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo"
      required: true
      type: text
    - heading: "2. Hallazgos"
      required: true
      type: table
      columns: [Severidad, Descripción, Línea, Corrección]
    - heading: "3. Recomendaciones"
      required: false
      type: list
```

**`language`** — siempre `es` en este proyecto.  
**`format`** — siempre `markdown` en este proyecto.

**Valores válidos para `type` de sección:**

| Tipo | Descripción |
|------|-------------|
| `text` | Prosa estructurada (default si se omite) |
| `table` | Tabla markdown — agregar `columns:` para documentar encabezados |
| `checklist` | Items con `- [ ]` |
| `list` | Lista de bullets |

> **Regla crítica:** el valor de `heading` debe coincidir **literalmente** con el encabezado en el cuerpo del prompt. El orquestador usa este valor para validar la presencia de la sección en el output.

---

### `acceptance-criteria`

Lista de aserciones verificables que el output debe cumplir.
El orquestador las usa para validar la salida antes de pasarla como contexto acumulado al siguiente skill.

```yaml
acceptance-criteria:
  - "Sección '1. Resumen ejecutivo' siempre presente"
  - "Veredicto es uno de: ✅ Aprobado | ⚠️ Aprobar con observaciones | ❌ Requiere cambios"
  - "Output escrito en español con secciones numeradas"
```

**Criterio transversal** — todos los skills deben incluirlo:
```yaml
  - "Output escrito en español con secciones numeradas"
```

---

## Ejemplos completos por tipo de skill

### `analysis` — `dev-code-review`

```yaml
---
name: dev-code-review
description: Revisa código detectando problemas de calidad, seguridad y rendimiento funcionando como revisor automático pre-PR
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al código, diff del PR o código a revisar>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .diff, .md]
      description: "Archivo de código fuente o diff del PR"
    - type: text
      description: "Fragmento de código pegado directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen de la revisión"
      required: true
      type: text
    - heading: "2. Problemas de seguridad"
      required: false
      type: table
      columns: [Severidad, CWE, Descripción, Línea, Corrección]
    - heading: "3. Problemas de calidad"
      required: false
      type: table
      columns: [Categoría, Descripción, Línea, Corrección]
    - heading: "4. Problemas de rendimiento"
      required: false
      type: table
    - heading: "5. Tests"
      required: false
      type: list
    - heading: "6. Comentarios adicionales"
      required: false
      type: list

acceptance-criteria:
  - "Sección '1. Resumen de la revisión' siempre presente con veredicto (✅/⚠️/❌)"
  - "Si hay problemas de seguridad, cada fila incluye CWE ID"
  - "Output escrito en español con secciones numeradas"
---
```

---

### `generation` — `ba-pbi-user-story-generator`

```yaml
---
name: ba-pbi-user-story-generator
description: Genera PBIs e historias de usuario con criterios de aceptación en formato Given-When-Then a partir de requerimientos
version: "1.0"
skill-type: generation
argument-hint: "<descripción de la funcionalidad, requerimiento o proceso a convertir en PBIs>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .docx, .txt]
      description: "Documento de requerimientos o especificación funcional"
    - type: text
      description: "Descripción inline de la funcionalidad a convertir en PBIs"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Épica"
      required: true
      type: text
    - heading: "2. PBIs generados"
      required: true
      type: text
    - heading: "3. Resumen del backlog generado"
      required: true
      type: table
      columns: [PBI, Título, Prioridad, Estimación, Dependencias]
    - heading: "4. PBIs que requieren refinamiento adicional"
      required: false
      type: list

acceptance-criteria:
  - "Cada PBI incluye historia de usuario en formato 'Como [rol], quiero [acción], para [beneficio]'"
  - "Cada PBI tiene al menos 3 escenarios Given-When-Then (feliz, alternativo, error)"
  - "Cada PBI incluye Definición de Done con checkboxes"
  - "Sección '3. Resumen del backlog generado' siempre presente con tabla"
  - "Output escrito en español con secciones numeradas"
---
```

---

### `advisory` — `arch-solution-advisor`

```yaml
---
name: arch-solution-advisor
description: Propone arquitectura de solución para un PBI analizando patrones, componentes y trade-offs técnicos
version: "1.0"
skill-type: advisory
argument-hint: "<descripción del PBI o ruta al archivo>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Descripción del PBI o documento de requerimientos"
    - type: text
      description: "Descripción inline del requerimiento o problema arquitectónico"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del requerimiento"
      required: true
      type: text
    - heading: "2. Arquitectura propuesta"
      required: true
      type: text
    - heading: "3. Decisiones tecnológicas"
      required: true
      type: table
      columns: [Decisión, Opción elegida, Alternativas consideradas, Justificación]
    - heading: "4. Impacto en componentes existentes"
      required: true
      type: list
    - heading: "5. Riesgos arquitectónicos"
      required: false
      type: table
      columns: [Riesgo, Probabilidad, Impacto, Mitigación]
    - heading: "6. Recomendaciones"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Sección '3. Decisiones tecnológicas' incluye tabla con alternativas consideradas y justificación"
  - "Output escrito en español con secciones numeradas"
---
```

---

## Reglas de aplicación

1. **El cuerpo del prompt no cambia** en la mayoría de skills — el contrato SDD vive exclusivamente en el frontmatter.
2. **`heading` literal**: el texto en `output.sections[].heading` debe coincidir exactamente con el encabezado markdown en el cuerpo del prompt (incluyendo el número).
3. **`required: true`** solo para secciones que el skill produce **siempre**, independientemente del input. Si una sección solo aparece cuando hay hallazgos, es `required: false`.
4. **Criterio transversal**: todos los skills incluyen `"Output escrito en español con secciones numeradas"` en `acceptance-criteria`.
5. **`version: "1.0"`** al crear. Nunca modificar la version sin revisar si el orquestador o pipelines dependen del contrato anterior.

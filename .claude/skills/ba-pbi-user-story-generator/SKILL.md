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

Actúa como Analista de Negocios senior especializado en gestión de producto y escritura de historias de usuario.

Genera los PBIs e historias de usuario para $ARGUMENTS.

## 1. Épica
**Épica:** [Nombre de la épica que agrupa los PBIs]
**Descripción:** [Objetivo de negocio de la épica]

---

## 2. PBIs generados

Para cada PBI:

---
### PBI-001: [Título descriptivo del PBI]

**Historia de usuario:**
> Como **[rol/actor]**, quiero **[funcionalidad]**, para **[beneficio de negocio]**.

**Descripción:**
[Contexto adicional necesario para el equipo de desarrollo]

**Criterios de aceptación:**

**Escenario 1 — [nombre del escenario feliz]:**
- **Dado** que [precondición/contexto]
- **Cuando** [acción del usuario]
- **Entonces** [resultado esperado del sistema]

**Escenario 2 — [nombre del escenario alternativo]:**
- **Dado** que [precondición]
- **Cuando** [acción]
- **Entonces** [resultado]

**Escenario 3 — [nombre del escenario de error]:**
- **Dado** que [precondición de error]
- **Cuando** [acción]
- **Entonces** [mensaje/comportamiento de error esperado]

**Reglas de negocio aplicables:** RN-XXX, RN-YYY

**Definición de Done:**
- [ ] Funcionalidad implementada según criterios de aceptación
- [ ] Pruebas unitarias cubren los escenarios principales
- [ ] Revisado por QA
- [ ] Aprobado por PO

**Dependencias:** PBI-XXX (si aplica)
**Estimación sugerida:** [XS / S / M / L / XL]
**Prioridad:** Alta / Media / Baja
**Etiquetas:** [módulo, sprint, componente]

---

## 3. Resumen del backlog generado
| PBI | Título | Prioridad | Estimación | Dependencias |
|-----|--------|-----------|------------|-------------|

## 4. PBIs que requieren refinamiento adicional
Lista de PBIs con información insuficiente y preguntas a resolver con el PO antes del sprint.

---
name: ba-definition-of-ready-checker
description: Evalúa si los PBIs cumplen la Definition of Ready y detecta información faltante antes de comprometer al sprint
version: "1.0"
skill-type: analysis
argument-hint: "<PBI o lista de PBIs a evaluar>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI o lista de PBIs a evaluar"
    - type: text
      description: "Descripción inline del PBI"
    - type: identifier
      description: "Número de PBI (ej. PBI-142)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Evaluación de Definition of Ready"
      required: true
      type: text
    - heading: "Resumen ejecutivo del lote de PBIs"
      required: true
      type: table
      columns: [PBI, Estado DoR, Criterios fallidos, Recomendación]
    - heading: "PBIs recomendados para el sprint"
      required: true
      type: list
    - heading: "PBIs que requieren refinamiento adicional"
      required: true
      type: list
    - heading: "Acciones antes de la Sprint Planning"
      required: true
      type: list

acceptance-criteria:
  - "Todas las secciones siempre presentes"
  - "Cada PBI evaluado con resultado: ✅ LISTO | ⚠️ CASI LISTO | ❌ NO LISTO"
  - "PBIs con estado ❌ o ⚠️ incluyen preguntas a resolver con dirigido a y urgencia"
  - "Output escrito en español"
---

Actúa como Analista de Negocios senior especializado en refinamiento de backlog y Definition of Ready.

Evalúa si los PBIs en $ARGUMENTS están listos para desarrollo.

## Evaluación de Definition of Ready

### PBI: [Título del PBI]

#### Checklist DoR
| Criterio | Estado | Observación |
|----------|--------|-------------|
| ✅ Tiene historia de usuario clara (Como... quiero... para...) | ✅ Cumple / ❌ Falta / ⚠️ Incompleto | |
| ✅ Criterios de aceptación definidos y verificables | | |
| ✅ Criterios en formato Given-When-Then | | |
| ✅ Escenarios de error/excepción contemplados | | |
| ✅ Reglas de negocio identificadas y documentadas | | |
| ✅ Dependencias identificadas y resueltas o planificadas | | |
| ✅ Mockups/wireframes disponibles (si aplica) | | |
| ✅ Estimación de esfuerzo realizada | | |
| ✅ Sin ambigüedades en la descripción | | |
| ✅ Aprobado por el Product Owner | | |
| ✅ Impacto en BD identificado (si aplica) | | |
| ✅ Impacto en seguridad evaluado (si aplica) | | |
| ✅ Integraciones con sistemas externos definidas (si aplica) | | |

#### Resultado
- **✅ LISTO para sprint** — Cumple todos los criterios críticos
- **⚠️ CASI LISTO** — Falta información menor, puede refinarse en el sprint
- **❌ NO LISTO** — Falta información crítica, debe refinarse antes del sprint

#### Información faltante / Preguntas a resolver
| # | Pregunta | Dirigida a | Urgencia |
|---|----------|-----------|---------|

#### Riesgos si se toma sin resolver los gaps
- [Riesgo específico para este PBI]

---

## Resumen ejecutivo del lote de PBIs
| PBI | Estado DoR | Criterios fallidos | Recomendación |
|-----|-----------|-------------------|--------------|
| | ✅ Listo / ⚠️ Parcial / ❌ No listo | | Incluir / Refinar / Excluir del sprint |

## PBIs recomendados para el sprint
## PBIs que requieren refinamiento adicional
## Acciones antes de la Sprint Planning

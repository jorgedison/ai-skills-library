---
name: qa-status-reporter
description: Genera resúmenes de estado de QA con métricas, bugs pendientes y bloqueos para dailies y reportes
version: "1.0"
skill-type: generation
argument-hint: "<estado actual de las pruebas, bugs registrados o métricas del sprint>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Estado actual de las pruebas, bugs registrados y métricas del sprint"
    - type: file
      formats: [.md, .txt, .csv]
      description: "Reporte de estado de pruebas o métricas del sprint"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Resumen ejecutivo"
      required: true
      type: text
    - heading: "Métricas de pruebas"
      required: true
      type: table
      columns: [Métrica, Valor]
    - heading: "Bugs por estado"
      required: true
      type: table
      columns: [Severidad, Abiertos, En resolución, Resueltos pendientes retesting]
    - heading: "Bloqueos activos"
      required: false
      type: table
      columns: [Bloqueo, PBI afectado, Responsable, Desde]
    - heading: "PBIs listos para promover"
      required: false
      type: list
    - heading: "Riesgos para el release"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 'Resumen ejecutivo', 'Métricas de pruebas' y 'Bugs por estado' siempre presentes"
  - "Sección 'Resumen ejecutivo' incluye estado general: 🟢 En tiempo | 🟡 En riesgo | 🔴 Retrasado"
  - "Output escrito en español"
---

Actúa como Analista de Calidad senior especializado en reporting y comunicación de estado de QA.

Genera el reporte de estado de QA basado en la información en $ARGUMENTS.

## Reporte de Estado QA

### Resumen ejecutivo
- Estado general: 🟢 En tiempo | 🟡 En riesgo | 🔴 Retrasado

### Métricas de pruebas
| Métrica | Valor |
|---------|-------|
| Casos planificados | |
| Casos ejecutados | |
| Casos pasados | |
| Casos fallidos | |
| Cobertura actual | |

### Bugs por estado
| Severidad | Abiertos | En resolución | Resueltos pendientes retesting |
|-----------|---------|--------------|-------------------------------|

### Bloqueos activos
| Bloqueo | PBI afectado | Responsable | Desde |
|---------|-------------|------------|-------|

### PBIs listos para promover
Lista de PBIs que pasaron QA.

### Riesgos para el release
Riesgos identificados que podrían impactar la fecha de release.

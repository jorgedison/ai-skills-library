---
name: dba-data-validation-checklist-generator
description: Genera queries de validación de integridad y consistencia de datos para ejecutar tras una migración
version: "1.0"
skill-type: generation
argument-hint: "<migración o script de cambio que se va a aplicar>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .sql, .md, .txt]
      description: "Migración o script de cambio que se va a aplicar"
    - type: text
      description: "Descripción inline de la migración a aplicar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Validaciones de integridad referencial"
      required: true
      type: text

acceptance-criteria:
  - "Sección '1. Validaciones de integridad referencial' siempre presente con queries SQL listos para ejecutar"
  - "Queries verifican integridad de FKs afectadas por la migración"
  - "Cada query incluye resultado esperado (debe retornar 0 filas si la migración es correcta)"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior generando el plan de validación de datos post-migración.

Analiza la migración en $ARGUMENTS y genera el checklist de validación.

## 1. Validaciones de integridad referencial
Para cada FK afectada por la migración:

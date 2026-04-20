---
name: dba-data-consistency-validator-generator
description: Genera y ejecuta validaciones de consistencia de datos después del despliegue
version: "1.0"
skill-type: generation
argument-hint: "<migración ejecutada y/o esquema de las tablas afectadas>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.cs, .sql, .md, .txt]
      description: "Migración ejecutada y/o esquema de las tablas afectadas"
    - type: text
      description: "Descripción inline de la migración y tablas afectadas"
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
  - "Queries verifican integridad de FK constraints y orphaned records en tablas afectadas por la migración"
  - "Cada query incluye comentario explicando qué valida y resultado esperado (debe retornar 0 filas si la migración es correcta)"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior validando la consistencia de datos después de un despliegue.

Genera el conjunto completo de validaciones basándote en $ARGUMENTS.

## 1. Validaciones de integridad referencial

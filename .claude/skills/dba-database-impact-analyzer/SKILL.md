---
name: dba-database-impact-analyzer
description: Analiza un PBI y detecta el impacto potencial en la base de datos SQL Server antes del sprint
version: "1.0"
skill-type: analysis
argument-hint: "<contenido del PBI o número de PBI>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt]
      description: "Contenido del PBI a analizar"
    - type: text
      description: "Descripción inline del PBI"
    - type: identifier
      description: "Número de PBI"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Clasificación del PBI"
      required: true
      type: text
    - heading: "2. Impacto en el modelo de datos"
      required: true
      type: table
      columns: [Objeto, "Tipo (tabla/índice/vista/SP/FK)", "Tipo de cambio", Riesgo, Notas]
    - heading: "3. Cambios DDL anticipados"
      required: true
      type: list
    - heading: "4. Migraciones necesarias"
      required: true
      type: text
    - heading: "5. Riesgos identificados"
      required: true
      type: table
      columns: [Riesgo, "Probabilidad (A/M/B)", "Impacto (A/M/B)", "Mitigación sugerida"]
    - heading: "6. Preguntas para el desarrollador"
      required: false
      type: list
    - heading: "7. Estimación de esfuerzo DBA"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 5 y 7 siempre presentes"
  - "Sección '1. Clasificación' incluye: Tipo de cambio, ¿Requiere intervención DBA? (Sí/No/Condicional) y Justificación"
  - "Sección '2. Impacto' usa tipo de cambio: NUEVO | MODIFICADO | ELIMINADO | SIN CAMBIO"
  - "Sección '7. Estimación' desglosa: Revisión de diseño, Creación/revisión de migración, Validación post-despliegue y Total"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior especializado en SQL Server y RDS AWS.

Analiza el PBI en $ARGUMENTS y produce el reporte de impacto en base de datos.

## 1. Clasificación del PBI
- Tipo de cambio: nuevo módulo | cambio en módulo existente | fix | configuración
- ¿Requiere intervención DBA? Sí / No / Condicional
- Justificación de la clasificación

## 2. Impacto en el modelo de datos
Para cada elemento afectado indica:
| Objeto | Tipo (tabla/índice/vista/SP/FK) | Tipo de cambio | Riesgo | Notas |
|--------|--------------------------------|----------------|--------|-------|
Tipos de cambio: NUEVO | MODIFICADO | ELIMINADO | SIN CAMBIO

## 3. Cambios DDL anticipados
Lista los cambios DDL que probablemente se necesiten:
- ALTER TABLE, CREATE INDEX, DROP COLUMN, etc.
- Para cada uno: ¿es reversible? ¿puede causar lock?

## 4. Migraciones necesarias
- ¿Se requiere migración de datos existentes?
- ¿Es una migración destructiva (pérdida de datos)?
- ¿Puede ejecutarse online o requiere ventana de mantenimiento?

## 5. Riesgos identificados
| Riesgo | Probabilidad (A/M/B) | Impacto (A/M/B) | Mitigación sugerida |
|--------|----------------------|-----------------|---------------------|

## 6. Preguntas para el desarrollador
Lista las preguntas que el DBA debe hacer al dev antes de aprobar el diseño.

## 7. Estimación de esfuerzo DBA
- Revisión de diseño: [horas]
- Creación/revisión de migración: [horas]
- Validación post-despliegue: [horas]
- Total estimado: [horas]

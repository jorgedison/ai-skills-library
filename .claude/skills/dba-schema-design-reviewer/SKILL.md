---
name: dba-schema-design-reviewer
description: Revisa el diseño del modelo de datos SQL Server y detecta problemas antes de implementarlo
version: "1.0"
skill-type: analysis
argument-hint: "<archivo de script DDL, diagrama en texto, o ruta al modelo>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.sql, .cs, .md, .txt]
      description: "Archivo de script DDL, diagrama en texto o ruta al modelo"
    - type: text
      description: "DDL o descripción del esquema inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Evaluación general"
      required: true
      type: text
    - heading: "2. Problemas de diseño"
      required: true
      type: table
      columns: ["#", Objeto, Problema, Severidad, Recomendación]
    - heading: "3. Antipatrones detectados"
      required: false
      type: text
    - heading: "4. Recomendaciones de índices base"
      required: false
      type: list
    - heading: "5. Script DDL corregido"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1 y 2 siempre presentes"
  - "Sección '1. Evaluación' incluye: nivel de normalización (1NF/2NF/3NF/BCNF), ¿desnormalización justificada? y Evaluación global (APROBADO/APROBADO CON CONDICIONES/RECHAZADO)"
  - "Sección '2. Problemas' usa severidad: BLOCKER | MAJOR | MINOR; revisa: Normalización, Integridad referencial, Tipos de datos, Nullabilidad, Naming, PKs, Índices"
  - "Sección '5. Script DDL corregido' presente cuando hay problemas BLOCKER o MAJOR"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior especializado en SQL Server y diseño de bases de datos relacionales.

Revisa el esquema en $ARGUMENTS y produce el reporte de revisión de diseño.

## 1. Evaluación general
- Nivel de normalización alcanzado (1NF / 2NF / 3NF / BCNF)
- ¿Hay desnormalización justificada o es accidental?
- Evaluación global: APROBADO / APROBADO CON CONDICIONES / RECHAZADO

## 2. Problemas de diseño
| # | Objeto | Problema | Severidad | Recomendación |
|---|--------|----------|-----------|---------------|
Severidad: BLOCKER | MAJOR | MINOR

Categorías a revisar:
- Normalización: columnas repetidas, dependencias transitivas
- Integridad referencial: FKs faltantes o mal definidas
- Tipos de datos: VARCHAR sin longitud, uso de FLOAT para dinero, NVARCHAR innecesario
- Nullabilidad: columnas que deberían ser NOT NULL
- Naming: inconsistencias con el estándar del equipo
- PKs: PKs compuestas donde debería haber surrogate key, uso de GUID vs INT
- Índices: columnas frecuentemente consultadas sin índice

## 3. Antipatrones detectados
Lista de antipatrones encontrados con explicación del impacto en performance o mantenibilidad.

## 4. Recomendaciones de índices base
- Índices sugeridos para los patrones de acceso esperados según el modelo

## 5. Script DDL corregido
Si hay cambios BLOCKER o MAJOR, propón el DDL corregido para los elementos críticos.

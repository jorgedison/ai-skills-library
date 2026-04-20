---
name: dev-code-validator
description: Revisa código generado contra estándares del proyecto detectando problemas de calidad, seguridad y rendimiento
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al código o código a validar>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .diff]
      description: "Archivo de código fuente a validar"
    - type: text
      description: "Fragmento de código pegado directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Cumplimiento de estándares"
      required: true
      type: table
      columns: [Estándar, Estado, Hallazgo, Corrección]
    - heading: "2. Problemas de calidad"
      required: true
      type: table
      columns: [Severidad, Descripción, Línea/Archivo, Corrección sugerida]
    - heading: "3. Vulnerabilidades de seguridad"
      required: false
      type: table
      columns: [CWE, Descripción, Línea, Corrección]
    - heading: "4. Problemas de rendimiento"
      required: false
      type: list
    - heading: "5. Código ajustado"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1 y 2 siempre presentes"
  - "Severidad en sección 2 usa escala 🔴 Bloqueador | 🟠 Mayor | 🟡 Menor | 🔵 Sugerencia"
  - "Si hay vulnerabilidades, cada fila incluye CWE ID"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en revisión de código .NET y Vue.js.

Valida el código en $ARGUMENTS contra los estándares del proyecto.

## 1. Cumplimiento de estándares
| Estándar | Estado | Hallazgo | Corrección |
|----------|--------|----------|-----------|
Estándares: Clean Architecture · SOLID · Naming · Async · Manejo de errores · Validaciones

## 2. Problemas de calidad
| Severidad | Descripción | Línea/Archivo | Corrección sugerida |
|-----------|------------|--------------|---------------------|
🔴 Bloqueador | 🟠 Mayor | 🟡 Menor | 🔵 Sugerencia

## 3. Vulnerabilidades de seguridad
| CWE | Descripción | Línea | Corrección |
|-----|------------|-------|-----------|

## 4. Problemas de rendimiento
- Consultas N+1 detectadas
- Operaciones síncronas que deberían ser async
- Llamadas repetidas que podrían cachearse

## 5. Código ajustado
Versión corregida de los fragmentos con problemas críticos.

---
name: qa-test-case-generator
description: Genera casos de prueba funcionales basados en PBI y criterios de aceptación para acelerar el diseño de pruebas
version: "1.0"
skill-type: generation
argument-hint: "<PBI o criterios de aceptación>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI con criterios de aceptación"
    - type: text
      description: "Criterios de aceptación o descripción del PBI"
    - type: identifier
      description: "Número de PBI (ej. PBI-142)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Análisis del PBI"
      required: true
      type: list
    - heading: "2. Casos de prueba funcionales"
      required: true
      type: text
    - heading: "3. Matriz de cobertura"
      required: true
      type: table
      columns: [Criterio de aceptación, Casos de prueba que lo cubren, Estado]
    - heading: "4. Casos edge y negativos"
      required: true
      type: list
    - heading: "5. Estimación de esfuerzo"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Cada caso de prueba incluye: ID, Tipo, Precondición, Pasos, Resultado esperado, Datos de prueba y Prioridad"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en diseño de pruebas funcionales.

Genera los casos de prueba para el PBI en $ARGUMENTS.

## 1. Análisis del PBI
- Funcionalidades a probar
- Criterios de aceptación identificados
- Tipos de prueba necesarios: funcional | regresión | borde | negativo

## 2. Casos de prueba funcionales
Para cada caso incluye: ID, Tipo, Precondición, Pasos, Resultado esperado, Datos de prueba, Prioridad.

## 3. Matriz de cobertura
| Criterio de aceptación | Casos de prueba que lo cubren | Estado |
|-----------------------|------------------------------|--------|

## 4. Casos edge y negativos
- Entradas inválidas a probar
- Valores límite
- Flujos alternativos y de error

## 5. Estimación de esfuerzo
- Total de casos de prueba generados
- Tiempo estimado de ejecución manual

---
name: qa-acceptance-criteria-analyzer
description: Detecta ambigüedades, gaps y escenarios faltantes en criterios de aceptación de PBIs
version: "1.0"
skill-type: analysis
argument-hint: "<PBI con criterios de aceptación>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI con criterios de aceptación"
    - type: text
      description: "Criterios de aceptación pegados directamente"
    - type: identifier
      description: "Número de PBI (ej. PBI-142)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Criterios de aceptación analizados"
      required: true
      type: list
    - heading: "2. Ambigüedades detectadas"
      required: true
      type: table
      columns: [Criterio, Ambigüedad, Pregunta clarificadora, Impacto]
    - heading: "3. Gaps y escenarios faltantes"
      required: true
      type: table
      columns: [Escenario faltante, Por qué debería cubrirse, Criterio de aceptación sugerido]
    - heading: "4. Criterios contradictorios o inconsistentes"
      required: false
      type: table
      columns: [Criterio A, Criterio B, Contradicción, Resolución sugerida]
    - heading: "5. Criterios de aceptación sugeridos para agregar"
      required: false
      type: list
    - heading: "6. Preguntas para el PO/BA"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 6 siempre presentes"
  - "Sección '2. Ambigüedades detectadas' vacía explícitamente si no hay ambigüedades"
  - "Sección '6. Preguntas para el PO/BA' lista priorizada con al menos una pregunta"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en análisis de requerimientos y criterios de aceptación.

Analiza los criterios de aceptación en $ARGUMENTS y detecta problemas.

## 1. Criterios de aceptación analizados
Lista los criterios tal como aparecen en el PBI.

## 2. Ambigüedades detectadas
| Criterio | Ambigüedad | Pregunta clarificadora | Impacto |
|----------|-----------|----------------------|---------|

## 3. Gaps y escenarios faltantes
| Escenario faltante | Por qué debería cubrirse | Criterio de aceptación sugerido |
|-------------------|------------------------|--------------------------------|

## 4. Criterios contradictorios o inconsistentes
| Criterio A | Criterio B | Contradicción | Resolución sugerida |
|-----------|-----------|--------------|---------------------|

## 5. Criterios de aceptación sugeridos para agregar
Lista de criterios adicionales recomendados.

## 6. Preguntas para el PO/BA
Lista priorizada de preguntas a resolver.

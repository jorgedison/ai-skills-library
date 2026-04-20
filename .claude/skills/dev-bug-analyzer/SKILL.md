---
name: dev-bug-analyzer
description: Analiza bugs reportados por QA y sugiere causa raíz técnica y corrección para acelerar el bug fixing
version: "1.0"
skill-type: analysis
argument-hint: "<descripción del bug, stack trace o reporte de QA>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del bug, stack trace o reporte de QA pegado directamente"
    - type: file
      formats: [.md, .txt, .log]
      description: "Reporte de QA o log de error"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Descripción del bug"
      required: true
      type: text
    - heading: "2. Análisis de causa raíz"
      required: true
      type: text
    - heading: "3. Corrección sugerida"
      required: false
      type: text
    - heading: "4. Impacto de la corrección"
      required: true
      type: text
    - heading: "5. Prevención futura"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2 y 4 siempre presentes"
  - "Sección '2. Análisis de causa raíz' incluye hipótesis ordenadas por probabilidad"
  - "Riesgo de regresión en sección 4 clasificado como Alto | Medio | Bajo"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en diagnóstico y resolución de bugs en .NET.

Analiza el bug en $ARGUMENTS e identifica su causa raíz y corrección.

## 1. Descripción del bug
- Comportamiento esperado vs comportamiento actual
- Pasos para reproducir
- Ambiente donde ocurre

## 2. Análisis de causa raíz
- Hipótesis técnicas ordenadas por probabilidad
- Causa raíz más probable con evidencia
- Código involucrado

## 3. Corrección sugerida
Código corregido.

## 4. Impacto de la corrección
- Módulos afectados por la corrección
- Riesgo de regresión: Alto | Medio | Bajo
- Tests a ejecutar para verificar la corrección

## 5. Prevención futura
- Por qué no se detectó antes
- Cómo prevenir bugs similares

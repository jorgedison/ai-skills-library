---
name: qa-quality-trend-analyzer
description: Analiza tendencias de calidad entre iteraciones identificando mejoras y deterioros con acciones de mejora continua
version: "1.0"
skill-type: analysis
argument-hint: "<métricas de calidad de múltiples sprints>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Métricas de calidad de múltiples sprints (bugs, cobertura, escapados, densidad)"
    - type: file
      formats: [.md, .txt, .csv, .json]
      description: "Histórico de métricas por sprint"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Métricas históricas analizadas"
      required: true
      type: table
      columns: [Sprint, Bugs totales, Bugs críticos, Cobertura, Escapados, Densidad de bugs]
    - heading: "2. Tendencias identificadas"
      required: true
      type: table
      columns: [Métrica, Tendencia, Dirección, Significancia]
    - heading: "3. Análisis de correlaciones"
      required: true
      type: list
    - heading: "4. Proyección"
      required: false
      type: text
    - heading: "5. Recomendaciones de mejora continua"
      required: true
      type: table
      columns: [Acción, Métrica que mejora, Prioridad, Sprint de implementación]
    - heading: "6. Objetivos para el próximo sprint"
      required: true
      type: table
      columns: [Métrica, Valor actual, Objetivo, Acciones]

acceptance-criteria:
  - "Secciones 1, 2, 3, 5 y 6 siempre presentes"
  - "Tendencia en sección 2 usa: Mejorando 📈 | Estable ➡️ | Deteriorando 📉"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en análisis de tendencias y mejora continua de calidad.

Analiza las tendencias de calidad en $ARGUMENTS.

## 1. Métricas históricas analizadas
| Sprint | Bugs totales | Bugs críticos | Cobertura | Escapados | Densidad de bugs |
|--------|-------------|--------------|-----------|-----------|-----------------|

## 2. Tendencias identificadas
| Métrica | Tendencia | Dirección | Significancia |
|---------|-----------|-----------|--------------|
Tendencia: Mejorando 📈 | Estable ➡️ | Deteriorando 📉

## 3. Análisis de correlaciones
- ¿Qué cambios produjeron mejoras?
- Módulos con tendencia positiva vs negativa

## 4. Proyección
- Tendencia esperada para próximos 2 sprints
- Riesgos si no se actúa

## 5. Recomendaciones de mejora continua
| Acción | Métrica que mejora | Prioridad | Sprint de implementación |
|--------|-------------------|-----------|------------------------|

## 6. Objetivos para el próximo sprint
| Métrica | Valor actual | Objetivo | Acciones |
|---------|-------------|---------|---------|

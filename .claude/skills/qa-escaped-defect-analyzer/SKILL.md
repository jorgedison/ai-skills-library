---
name: qa-escaped-defect-analyzer
description: Analiza defectos escapados a producción y sugiere mejoras al proceso de QA para prevención futura
version: "1.0"
skill-type: analysis
argument-hint: "<descripción de los defectos encontrados en producción>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción de defectos escapados a producción"
    - type: file
      formats: [.md, .txt, .docx]
      description: "Reporte de defectos encontrados en producción"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de defectos escapados"
      required: true
      type: table
      columns: [Bug, Severidad, Módulo, Detectado por, Tiempo hasta detección]
    - heading: "2. Análisis de causa raíz por defecto"
      required: true
      type: table
      columns: [Bug, Por qué no se detectó en QA, Gap en el proceso, Tipo de fallo]
    - heading: "3. Patrones comunes"
      required: true
      type: list
    - heading: "4. Mejoras al proceso de QA"
      required: true
      type: table
      columns: [Mejora, Tipo, Prioridad, Esfuerzo, Fase de aplicación]
    - heading: "5. Casos de prueba a agregar"
      required: false
      type: list
    - heading: "6. KPIs de mejora"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Tipo de fallo en sección 2 clasificado como: Cobertura insuficiente | Caso no considerado | Error de datos | Ambiente diferente"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en mejora de procesos y análisis de defectos escapados.

Analiza los defectos escapados en $ARGUMENTS y genera recomendaciones de mejora.

## 1. Inventario de defectos escapados
| Bug | Severidad | Módulo | Detectado por | Tiempo hasta detección |
|-----|-----------|--------|--------------|------------------------|

## 2. Análisis de causa raíz por defecto
| Bug | Por qué no se detectó en QA | Gap en el proceso | Tipo de fallo |
|-----|---------------------------|------------------|--------------|
Tipo: Cobertura insuficiente · Caso no considerado · Error de datos · Ambiente diferente

## 3. Patrones comunes
- Módulos con más defectos escapados
- Tipos de prueba con más gaps
- Condiciones que producen escapes recurrentes

## 4. Mejoras al proceso de QA
| Mejora | Tipo | Prioridad | Esfuerzo | Fase de aplicación |
|--------|------|-----------|---------|-------------------|

## 5. Casos de prueba a agregar
Lista de casos que habrían detectado cada defecto escapado.

## 6. KPIs de mejora
- Métricas a monitorear
- Umbral objetivo para el próximo sprint

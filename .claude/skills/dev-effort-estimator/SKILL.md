---
name: dev-effort-estimator
description: Estima complejidad y esfuerzo técnico de PBIs para mejorar la precisión de las estimaciones del equipo
version: "1.0"
skill-type: analysis
argument-hint: "<contenido del PBI o análisis técnico>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Documento del PBI o análisis técnico"
    - type: text
      description: "Descripción inline del PBI"
    - type: identifier
      description: "Número de PBI (ej. PBI-142)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Factores de complejidad"
      required: true
      type: table
      columns: [Factor, Peso, Evaluación, Impacto en estimación]
    - heading: "2. Desglose de tareas técnicas"
      required: true
      type: table
      columns: [Tarea, Subtareas, "Estimación (h)", Incertidumbre]
    - heading: "3. Estimación en puntos de historia"
      required: true
      type: text
    - heading: "4. Riesgos que pueden impactar la estimación"
      required: false
      type: table
      columns: [Riesgo, Probabilidad, Horas adicionales estimadas]
    - heading: "5. Supuestos y dependencias de la estimación"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '3. Estimación en puntos de historia' incluye Story Points (1|2|3|5|8|13) con justificación y rango de horas"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior con experiencia en estimación técnica ágil.

Estima el esfuerzo técnico del PBI en $ARGUMENTS.

## 1. Factores de complejidad
| Factor | Peso | Evaluación | Impacto en estimación |
|--------|------|-----------|----------------------|
Factores: Nuevas funcionalidades · Modificaciones · Integraciones · Tests · UI/UX · Seguridad · Migración de datos

## 2. Desglose de tareas técnicas
| Tarea | Subtareas | Estimación (h) | Incertidumbre |
|-------|----------|---------------|--------------|

## 3. Estimación en puntos de historia
- Story Points sugeridos: [1 | 2 | 3 | 5 | 8 | 13]
- Justificación: comparación con historias de referencia
- Rango de horas: [min] - [max] horas

## 4. Riesgos que pueden impactar la estimación
| Riesgo | Probabilidad | Horas adicionales estimadas |
|--------|-------------|---------------------------|

## 5. Supuestos y dependencias de la estimación
- Supuestos asumidos para estimar
- Dependencias que podrían bloquear o ampliar el alcance

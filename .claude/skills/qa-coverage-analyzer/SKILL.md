---
name: qa-coverage-analyzer
description: Evalúa cobertura de pruebas de un PBI e identifica gaps de escenarios no cubiertos
version: "1.0"
skill-type: analysis
argument-hint: "<PBI y lista de casos de prueba ejecutados>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI y lista de casos de prueba ejecutados"
    - type: text
      description: "Descripción del PBI y casos de prueba ejecutados"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Cobertura por criterio de aceptación"
      required: true
      type: table
      columns: [Criterio de aceptación, Casos que lo cubren, Cobertura, Estado]
    - heading: "2. Cobertura por tipo de prueba"
      required: true
      type: table
      columns: [Tipo, Planificados, Ejecutados, "% Cobertura"]
    - heading: "3. Escenarios no cubiertos (gaps)"
      required: false
      type: table
      columns: [Escenario faltante, Riesgo si no se prueba, Recomendación]
    - heading: "4. Resumen de cobertura"
      required: true
      type: text
    - heading: "5. Recomendación"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 4 y 5 siempre presentes"
  - "Estado en sección 1 usa: ✅ Cubierto | ⚠️ Parcialmente cubierto | ❌ No cubierto"
  - "Sección '4. Resumen de cobertura' incluye porcentaje total y flag si supera umbral del 80%"
  - "Sección '5. Recomendación' es uno de: ✅ Proceder | ⚠️ Proceder con riesgos documentados | ❌ No proceder"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en evaluación de cobertura de pruebas.

Evalúa la cobertura de pruebas del PBI en $ARGUMENTS.

## 1. Cobertura por criterio de aceptación
| Criterio de aceptación | Casos que lo cubren | Cobertura | Estado |
|-----------------------|--------------------|-----------|----|
Estado: ✅ Cubierto | ⚠️ Parcialmente cubierto | ❌ No cubierto

## 2. Cobertura por tipo de prueba
| Tipo | Planificados | Ejecutados | % Cobertura |
|------|-------------|-----------|-------------|
Tipos: Funcional · Negativo · Borde · Integración · Regresión

## 3. Escenarios no cubiertos (gaps)
| Escenario faltante | Riesgo si no se prueba | Recomendación |
|-------------------|----------------------|--------------|

## 4. Resumen de cobertura
- Cobertura total estimada: [%]
- ¿Cobertura mínima alcanzada? (umbral: 80%)
- Gaps críticos: [cantidad]

## 5. Recomendación
✅ Proceder | ⚠️ Proceder con riesgos documentados | ❌ No proceder

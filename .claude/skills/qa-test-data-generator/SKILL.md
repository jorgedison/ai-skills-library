---
name: qa-test-data-generator
description: Genera datasets de prueba relevantes con edge cases y datos para escenarios de error
version: "1.0"
skill-type: generation
argument-hint: "<descripción de los escenarios de prueba o PBI>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI o descripción de los escenarios de prueba"
    - type: text
      description: "Descripción de los escenarios de prueba"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Escenarios de prueba cubiertos"
      required: true
      type: list
    - heading: "2. Datos de prueba — Happy Path"
      required: true
      type: text
    - heading: "3. Datos de prueba — Casos borde"
      required: true
      type: text
    - heading: "4. Datos de prueba — Casos negativos"
      required: true
      type: text
    - heading: "5. Consideraciones de datos sensibles"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Datos en secciones 2, 3 y 4 en formato JSON con descripción del escenario"
  - "Sección 3 incluye valores límite, máximos, mínimos y strings vacíos"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en preparación de datos de prueba.

Genera los datos de prueba para los escenarios en $ARGUMENTS.

## 1. Escenarios de prueba cubiertos
Lista de escenarios para los que se generan datos.

## 2. Datos de prueba — Happy Path
Datos válidos para el flujo principal en JSON.

## 3. Datos de prueba — Casos borde
Valores límite, máximos, mínimos, strings vacíos en JSON con descripción del escenario.

## 4. Datos de prueba — Casos negativos
Datos inválidos para probar validaciones con error esperado.

## 5. Consideraciones de datos sensibles
- Campos que deben enmascararse o anonimizarse
- Datos que no deben usarse en ambiente de QA
- Generación de datos sintéticos recomendada

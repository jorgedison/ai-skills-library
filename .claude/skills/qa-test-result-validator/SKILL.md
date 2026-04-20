---
name: qa-test-result-validator
description: Compara resultados obtenidos con resultados esperados y detecta desviaciones en la ejecución de pruebas
version: "1.0"
skill-type: analysis
argument-hint: "<resultado obtenido y resultado esperado de la prueba>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Resultado obtenido y resultado esperado de la prueba"
    - type: file
      formats: [.md, .txt, .json]
      description: "Reporte de ejecución de pruebas con resultados esperados y obtenidos"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Comparación de resultados"
      required: true
      type: table
      columns: [Campo/Elemento, Resultado esperado, Resultado obtenido, Estado, Desviación]
    - heading: "2. Desviaciones detectadas"
      required: true
      type: table
      columns: [Desviación, Severidad, "¿Es un bug?", Descripción técnica]
    - heading: "3. Análisis de causa de las desviaciones"
      required: false
      type: list
    - heading: "4. Veredicto"
      required: true
      type: text
    - heading: "5. Próximos pasos"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2 y 4 siempre presentes"
  - "Estado en sección 1 usa: ✅ Correcto | ❌ Incorrecto | ⚠️ Parcialmente correcto"
  - "Sección '4. Veredicto' es uno de: ✅ Pasa | ❌ Falla | ⚠️ Pasa con observaciones"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en validación de resultados de pruebas.

Compara los resultados en $ARGUMENTS y detecta desviaciones.

## 1. Comparación de resultados
| Campo / Elemento | Resultado esperado | Resultado obtenido | Estado | Desviación |
|-----------------|-------------------|-------------------|--------|-----------|
Estado: ✅ Correcto | ❌ Incorrecto | ⚠️ Parcialmente correcto

## 2. Desviaciones detectadas
| Desviación | Severidad | ¿Es un bug? | Descripción técnica |
|-----------|-----------|------------|---------------------|

## 3. Análisis de causa de las desviaciones
- Posible causa técnica por desviación
- ¿Error en la implementación o en el caso de prueba?

## 4. Veredicto
- Resultado: ✅ Pasa | ❌ Falla | ⚠️ Pasa con observaciones
- Bugs a reportar y observaciones

## 5. Próximos pasos
- Bugs a registrar
- Retesting requerido

---
name: ba-functional-deviation-detector
description: Compara una implementación con los requerimientos documentados y detecta desviaciones funcionales antes de QA
version: "1.0"
skill-type: analysis
argument-hint: "<descripción de la implementación o demo realizada> | <requerimientos o PBI de referencia>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI o requerimientos de referencia, más descripción de la implementación"
    - type: text
      description: "Descripción de la implementación realizada e indicación del PBI/requerimiento de referencia"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen de validación"
      required: true
      type: text
    - heading: "2. Matriz de conformidad"
      required: true
      type: table
      columns: [Criterio de aceptación, Estado, Tipo de desviación, Descripción]
    - heading: "3. Desviaciones identificadas"
      required: true
      type: text
    - heading: "4. Funcionalidades no implementadas"
      required: false
      type: table
      columns: [Requerimiento/Criterio, Estado, "¿Bloqueante?"]
    - heading: "5. Funcionalidades implementadas no requeridas (scope creep)"
      required: false
      type: table
    - heading: "6. Preguntas funcionales para el equipo de desarrollo"
      required: false
      type: table
      columns: ["#", Pregunta, Urgencia]
    - heading: "7. Veredicto final"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 7 siempre presentes"
  - "Sección '1. Resumen de validación' incluye resultado: ✅ Conforme | ⚠️ Desviaciones menores | ❌ Desviaciones críticas"
  - "Sección '7. Veredicto final' indica si está aprobado para QA: Sí | No | Condicional"
  - "Desviaciones en sección 3 clasificadas como 🔴 Críticas | 🟠 Significativas | 🟡 Menores"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en validación funcional y control de calidad de requerimientos.

Compara la implementación descrita en $ARGUMENTS contra los requerimientos de referencia y detecta desviaciones.

## 1. Resumen de validación
- PBI / Funcionalidad evaluada:
- Versión revisada:
- Fecha de revisión:
- **Resultado:** ✅ Conforme / ⚠️ Desviaciones menores / ❌ Desviaciones críticas

## 2. Matriz de conformidad

| Criterio de aceptación | Estado | Tipo de desviación | Descripción |
|------------------------|--------|-------------------|-------------|
| CA-001: [descripción] | ✅ Cumple / ❌ No cumple / ⚠️ Parcial | | |

## 3. Desviaciones identificadas

### 🔴 Desviaciones críticas (bloquean la aceptación)
| # | Requerimiento esperado | Comportamiento actual | Impacto en el negocio |
|---|----------------------|----------------------|----------------------|

### 🟠 Desviaciones significativas (deben corregirse antes del release)
| # | Requerimiento esperado | Comportamiento actual | Prioridad de corrección |
|---|----------------------|----------------------|------------------------|

### 🟡 Desviaciones menores (mejoras deseables)
| # | Descripción | Sugerencia |
|---|-------------|-----------|

## 4. Funcionalidades no implementadas
| Requerimiento / Criterio | Estado | ¿Bloqueante? |
|--------------------------|--------|-------------|

## 5. Funcionalidades implementadas no requeridas (scope creep)
| Funcionalidad extra | Evaluación | Recomendación: Mantener / Eliminar / Documentar como nuevo RF |
|--------------------|-----------|--------------------------------------------------------------|

## 6. Preguntas funcionales para el equipo de desarrollo
| # | Pregunta | Urgencia |
|---|----------|---------|

## 7. Veredicto final
- **¿Aprobado para QA?** Sí / No / Condicional
- **Condiciones para aprobación:** [lista de correcciones requeridas]
- **Recomendación al PO:** [acción sugerida]

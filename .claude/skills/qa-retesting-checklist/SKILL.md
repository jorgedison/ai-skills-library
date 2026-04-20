---
name: qa-retesting-checklist
description: Genera checklist específico de retesting por bug corregido incluyendo escenarios relacionados
version: "1.0"
skill-type: generation
argument-hint: "<descripción del bug corregido o reporte de bug>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del bug corregido"
    - type: file
      formats: [.md, .txt]
      description: "Reporte del bug corregido"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Verificación de la corrección directa"
      required: true
      type: table
      columns: ["#", Verificación, Pasos, Resultado esperado, "✅/❌"]
    - heading: "2. Escenarios relacionados (regresión asociada)"
      required: false
      type: table
      columns: ["#", Escenario, Por qué es relevante, Resultado esperado, "✅/❌"]
    - heading: "3. Casos borde del área corregida"
      required: false
      type: table
      columns: ["#", Caso borde, Datos a usar, Resultado esperado, "✅/❌"]
    - heading: "4. Criterios de cierre del bug"
      required: true
      type: checklist
    - heading: "5. Veredicto del retesting"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 4 y 5 siempre presentes"
  - "Sección '5. Veredicto del retesting' es uno de: ✅ Cerrado | ❌ Reabierto | ⚠️ Cerrado con observaciones"
  - "Sección '4. Criterios de cierre del bug' incluye checkboxes - [ ]"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en retesting y validación de correcciones.

Genera el checklist de retesting para el bug en $ARGUMENTS.

## Checklist de Retesting — [ID del Bug]

### 1. Verificación de la corrección directa
| # | Verificación | Pasos | Resultado esperado | ✅/❌ |
|---|-------------|-------|-------------------|-------|

### 2. Escenarios relacionados (regresión asociada)
| # | Escenario | Por qué es relevante | Resultado esperado | ✅/❌ |
|---|-----------|---------------------|-------------------|-------|

### 3. Casos borde del área corregida
| # | Caso borde | Datos a usar | Resultado esperado | ✅/❌ |
|---|-----------|-------------|-------------------|-------|

### 4. Criterios de cierre del bug
- [ ] El bug original ya no se reproduce
- [ ] Los escenarios relacionados no presentan regresión
- [ ] Los casos borde se comportan correctamente
- [ ] Se verificó en el mismo ambiente donde se detectó

### 5. Veredicto del retesting
✅ Cerrado | ❌ Reabierto | ⚠️ Cerrado con observaciones

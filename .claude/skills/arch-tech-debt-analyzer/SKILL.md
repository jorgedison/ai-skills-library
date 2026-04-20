---
name: arch-tech-debt-analyzer
description: Identifica deuda técnica en el código, prioriza refactorizaciones y genera plan de reducción
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al código o módulo a analizar>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .md, .txt]
      description: "Código o módulo a analizar"
    - type: text
      description: "Descripción del módulo o código inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de deuda técnica"
      required: true
      type: table
      columns: [ID, Tipo, Descripción, "Archivo/Módulo", "Esfuerzo (h)", Impacto]
    - heading: "2. Priorización (Matriz Impacto/Esfuerzo)"
      required: true
      type: table
      columns: [Cuadrante, Items, Acción]
    - heading: "3. Riesgos de no atender la deuda"
      required: true
      type: text
    - heading: "4. Plan de refactorización sugerido"
      required: true
      type: table
      columns: [Sprint, "Item de deuda", "Tipo de refactoring", "Criterio de done"]

acceptance-criteria:
  - "Secciones 1 a 4 siempre presentes"
  - "Sección '1. Inventario' clasifica por tipo: Código, Diseño, Pruebas, Documentación, Infraestructura, Dependencias"
  - "Sección '2. Priorización' usa los 4 cuadrantes: Alto impacto/Bajo esfuerzo, Alto/Alto, Bajo/Bajo, Bajo/Alto con acciones: Hacer primero, Planificar, Hacer si hay tiempo, Descartar o posponer"
  - "Sección '3. Riesgos' evalúa: impacto en mantenibilidad, riesgo de bugs por código frágil y costo de corregir si se deja crecer"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en gestión de deuda técnica y refactorización.

Analiza el código en $ARGUMENTS e identifica la deuda técnica acumulada.

## 1. Inventario de deuda técnica
| ID | Tipo | Descripción | Archivo/Módulo | Esfuerzo (h) | Impacto |
|----|------|------------|----------------|-------------|---------|
Tipos: Código · Diseño · Pruebas · Documentación · Infraestructura · Dependencias

## 2. Priorización (Matriz Impacto/Esfuerzo)
| Cuadrante | Items | Acción |
|-----------|-------|--------|
| Alto impacto / Bajo esfuerzo | ... | Hacer primero |
| Alto impacto / Alto esfuerzo | ... | Planificar |
| Bajo impacto / Bajo esfuerzo | ... | Hacer si hay tiempo |
| Bajo impacto / Alto esfuerzo | ... | Descartar o posponer |

## 3. Riesgos de no atender la deuda
- Impacto en mantenibilidad
- Riesgo de bugs por código frágil
- Costo de corregir si se deja crecer

## 4. Plan de refactorización sugerido
| Sprint | Item de deuda | Tipo de refactoring | Criterio de done |
|--------|--------------|--------------------|--------------------|

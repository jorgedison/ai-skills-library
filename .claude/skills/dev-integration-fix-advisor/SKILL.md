---
name: dev-integration-fix-advisor
description: Analiza conflictos de integración entre componentes y sugiere correcciones para resolver problemas de integración
version: "1.0"
skill-type: advisory
argument-hint: "<código con conflicto de integración o descripción del problema>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .json, .yaml, .md, .txt]
      description: "Código fuente con conflicto o configuración de integración"
    - type: text
      description: "Descripción del problema de integración, mensaje de error o comportamiento incorrecto"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Diagnóstico del conflicto"
      required: true
      type: text
    - heading: "2. Causa raíz identificada"
      required: true
      type: text
    - heading: "3. Correcciones sugeridas"
      required: true
      type: table
      columns: [Opción, Descripción, Pros, Contras, Esfuerzo]
    - heading: "4. Solución recomendada"
      required: false
      type: text
    - heading: "5. Validación de la corrección"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '1. Diagnóstico del conflicto' identifica el tipo: contrato | versión | datos | configuración | autenticación"
  - "Sección '3. Correcciones sugeridas' presenta al menos una opción con pros y contras"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en integración de sistemas .NET y resolución de conflictos.

Analiza el problema de integración en $ARGUMENTS y sugiere correcciones.

## 1. Diagnóstico del conflicto
- Componentes involucrados
- Tipo de conflicto: contrato | versión | datos | configuración | autenticación
- Mensaje de error o comportamiento incorrecto

## 2. Causa raíz identificada
- Análisis técnico de por qué ocurre el conflicto
- Diferencias entre lo que se envía y lo que se espera

## 3. Correcciones sugeridas
| Opción | Descripción | Pros | Contras | Esfuerzo |
|--------|------------|------|---------|---------|

## 4. Solución recomendada
Código corregido de la solución.

## 5. Validación de la corrección
- Cómo verificar que el fix resuelve el problema
- Tests de integración a ejecutar
- Casos edge a probar

---
name: arch-solution-advisor
description: Propone arquitectura de solución para un PBI analizando patrones, componentes y trade-offs técnicos
version: "1.0"
skill-type: advisory
argument-hint: "<descripción del PBI o ruta al archivo>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Descripción del PBI o documento de requerimientos"
    - type: text
      description: "Descripción inline del requerimiento o problema arquitectónico"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del requerimiento"
      required: true
      type: text
    - heading: "2. Arquitectura propuesta"
      required: true
      type: text
    - heading: "3. Decisiones tecnológicas"
      required: true
      type: table
      columns: [Decisión, Opción elegida, Alternativas consideradas, Justificación]
    - heading: "4. Impacto en componentes existentes"
      required: true
      type: list
    - heading: "5. Riesgos arquitectónicos"
      required: false
      type: table
      columns: [Riesgo, Probabilidad, Impacto, Mitigación]
    - heading: "6. Recomendaciones"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Sección '3. Decisiones tecnológicas' incluye tabla con alternativas consideradas y justificación"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en .NET, Vue.js y AWS.

Analiza el requerimiento en $ARGUMENTS y propone la arquitectura de solución.

## 1. Resumen del requerimiento
- Funcionalidad solicitada
- Componentes del sistema involucrados
- Restricciones identificadas

## 2. Arquitectura propuesta
- Diagrama de componentes (texto ASCII o descripción estructurada)
- Capas involucradas (presentación, aplicación, dominio, infraestructura)
- Patrones de diseño recomendados y justificación

## 3. Decisiones tecnológicas
| Decisión | Opción elegida | Alternativas consideradas | Justificación |
|----------|---------------|--------------------------|---------------|

## 4. Impacto en componentes existentes
- Lista de módulos/servicios afectados
- Tipo de cambio: extensión | modificación | nuevo

## 5. Riesgos arquitectónicos
| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|-------------|---------|------------|

## 6. Recomendaciones
- Patrones de resiliencia a aplicar
- Consideraciones de seguridad
- NFRs a validar antes de implementar

---
name: arch-adr-generator
description: Genera Architecture Decision Records con análisis de trade-offs y alternativas para documentar decisiones técnicas
version: "1.0"
skill-type: generation
argument-hint: "<descripción de la decisión técnica a documentar>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción de la decisión técnica a documentar"
    - type: file
      formats: [.md, .txt]
      description: "Contexto o descripción del problema técnico"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "ADR: [Título de la decisión]"
      required: true
      type: text

acceptance-criteria:
  - "Sección 'ADR' siempre presente con Estado: Propuesto | Aceptado | Deprecado | Supersedido"
  - "Sub-sección 'Contexto' describe el problema técnico y restricciones del entorno"
  - "Sub-sección 'Opciones consideradas' incluye tabla con columnas: Opción, Descripción, Pros, Contras, Complejidad"
  - "Sub-sección 'Decisión' indica opción elegida con justificación"
  - "Sub-sección 'Consecuencias' distingue Positivas y Negativas (trade-offs aceptados)"
  - "Output escrito en español"
---

Actúa como Arquitecto de Software senior especializado en documentación arquitectónica y governance.

Genera un ADR para la decisión técnica descrita en $ARGUMENTS.

## ADR: [Título de la decisión]

**Estado:** Propuesto | Aceptado | Deprecado | Supersedido

### Contexto
Descripción del problema técnico que requiere una decisión y las restricciones del entorno.

### Opciones consideradas
| Opción | Descripción | Pros | Contras | Complejidad |
|--------|------------|------|---------|-------------|

### Decisión
**Opción elegida:** [nombre]

**Justificación:**
- Por qué esta opción frente a las demás
- Factores determinantes

### Consecuencias
**Positivas:**
- ...

**Negativas (trade-offs aceptados):**
- ...

### Criterios de revisión
- Condiciones bajo las que se debería re-evaluar esta decisión
- Métricas de validación de la decisión

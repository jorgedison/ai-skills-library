---
name: qa-uat-guide-generator
description: Genera guías de pruebas UAT para cliente/PO con escenarios y resultados esperados
version: "1.0"
skill-type: generation
argument-hint: "<PBI o funcionalidades a validar en UAT>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI o especificación de funcionalidades a validar en UAT"
    - type: text
      description: "Descripción de las funcionalidades a validar"
    - type: identifier
      description: "Número de PBI (ej. PBI-142)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Objetivo de la prueba"
      required: true
      type: text
    - heading: "Acceso al sistema"
      required: false
      type: list
    - heading: "Escenarios de prueba"
      required: true
      type: text
    - heading: "Cómo reportar un problema"
      required: true
      type: text
    - heading: "Criterios de aceptación del cliente"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 'Objetivo de la prueba', 'Escenarios de prueba', 'Cómo reportar un problema' y 'Criterios de aceptación del cliente' siempre presentes"
  - "Lenguaje de negocio, NO técnico en todo el documento"
  - "Cada escenario incluye objetivo, datos a usar, pasos claros y resultado esperado"
  - "Output escrito en español"
---

Actúa como Analista de Calidad senior especializado en pruebas de aceptación del usuario (UAT).

Genera la guía de UAT para las funcionalidades en $ARGUMENTS.
La guía debe estar en lenguaje de negocio, NO técnico.

## Guía de Pruebas UAT

### Objetivo de la prueba
Descripción en lenguaje de negocio de qué se va a validar.

### Acceso al sistema
- URL del ambiente
- Usuario de prueba

### Escenarios de prueba
Para cada escenario en lenguaje de negocio:
- Objetivo
- Datos a usar
- Pasos claros para el usuario final
- Resultado esperado (qué verá el usuario)
- ¿Pasó? Sí / No / Con observaciones

### Cómo reportar un problema
- Qué información incluir
- A quién contactar
- Plantilla simplificada de reporte

### Criterios de aceptación del cliente
Lista de criterios en lenguaje de negocio.

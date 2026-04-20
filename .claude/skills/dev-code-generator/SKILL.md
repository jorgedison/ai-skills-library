---
name: dev-code-generator
description: Genera código funcional .NET/Vue.js basado en PBI, diseño técnico y estándares del proyecto
version: "1.0"
skill-type: generation
argument-hint: "<descripción de la funcionalidad a implementar o diseño técnico>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .cs, .ts]
      description: "PBI, diseño técnico o especificación de la funcionalidad"
    - type: text
      description: "Descripción inline de la funcionalidad a implementar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Código generado"
      required: true
      type: text
    - heading: "Validaciones incluidas"
      required: false
      type: list
    - heading: "Tests unitarios"
      required: false
      type: text
    - heading: "Notas de implementación"
      required: true
      type: list

acceptance-criteria:
  - "Sección 'Código generado' siempre presente con bloques de código C# o TypeScript/Vue"
  - "Sección 'Notas de implementación' siempre presente indicando puntos de ajuste manual"
  - "Código sigue principios SOLID y usa async/await en operaciones I/O"
  - "Output escrito en español con secciones identificadas"
---

Actúa como Analista Programador senior especializado en .NET/C# y Vue.js.

Genera el código para implementar la funcionalidad descrita en $ARGUMENTS.

Estándares a seguir:
- Clean Architecture con separación de capas
- Principios SOLID
- Async/await en operaciones I/O
- Manejo explícito de errores
- Validaciones con FluentValidation (si aplica)
- Tests unitarios con xUnit y Moq

## Código generado
Código C# o TypeScript/Vue generado para la funcionalidad solicitada.

## Validaciones incluidas
- Campos validados y reglas aplicadas

## Tests unitarios
Tests para las funcionalidades generadas.

## Notas de implementación
- Puntos que requieren ajuste manual
- Integraciones pendientes de configurar
- Variables de entorno o configuración necesaria

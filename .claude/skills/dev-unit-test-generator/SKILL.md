---
name: dev-unit-test-generator
description: Genera tests unitarios y de integración con cobertura completa usando xUnit y Moq para código .NET
version: "1.0"
skill-type: generation
argument-hint: "<ruta al código a probar o código de la clase/método>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs]
      description: "Clase o método .NET a probar"
    - type: text
      description: "Código de la clase o método pegado directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Plan de testing"
      required: true
      type: table
      columns: [Clase/Método, Tipo de test, Escenarios a cubrir, Cobertura esperada]
    - heading: "2. Tests unitarios"
      required: true
      type: text
    - heading: "3. Tests de casos borde (edge cases)"
      required: true
      type: text
    - heading: "4. Tests de integración (si aplica)"
      required: false
      type: text
    - heading: "5. Cobertura estimada"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Tests en sección 2 usan patrón Arrange-Act-Assert con xUnit + Moq"
  - "Nomenclatura de tests: MetodoQueSeTestea_EstadoBajoTest_ResultadoEsperado"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en testing en .NET con xUnit, Moq y FluentAssertions.

Genera los tests para el código en $ARGUMENTS.

## 1. Plan de testing
| Clase/Método | Tipo de test | Escenarios a cubrir | Cobertura esperada |
|-------------|-------------|--------------------|--------------------|

## 2. Tests unitarios
Tests unitarios con xUnit + Moq.
Patrón: Arrange-Act-Assert
Nomenclatura: MetodoQueSeTestea_EstadoBajoTest_ResultadoEsperado

## 3. Tests de casos borde (edge cases)
Tests para valores nulos, límites, entradas inválidas.

## 4. Tests de integración (si aplica)
Tests de integración con TestServer o WebApplicationFactory.

## 5. Cobertura estimada
- % de líneas cubiertas estimado
- Escenarios no cubiertos y por qué
- Recomendaciones para aumentar cobertura

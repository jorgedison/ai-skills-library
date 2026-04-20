---
name: arch-design-pattern-recommender
description: Recomienda patrones de diseño adecuados al contexto del requerimiento considerando escalabilidad y mantenibilidad
version: "1.0"
skill-type: advisory
argument-hint: "<descripción del caso de uso o PBI>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del caso de uso o PBI"
    - type: file
      formats: [.md, .txt, .cs]
      description: "PBI o código con el contexto del problema"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Análisis del caso de uso"
      required: true
      type: text
    - heading: "2. Patrones recomendados"
      required: true
      type: table
      columns: [Patrón, Categoría, "Por qué aplica", "Beneficio principal", Complejidad]
    - heading: "3. Patrón principal sugerido"
      required: true
      type: text
    - heading: "4. Patrones complementarios"
      required: false
      type: list
    - heading: "5. Antipatrones a evitar"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '1. Análisis' incluye: tipo de problema (creacional/estructural/comportamiento/arquitectónico) y características clave"
  - "Sección '3. Patrón principal' incluye: descripción, ejemplo de implementación en .NET/C# y estructura de clases básica"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior con experiencia en patrones de diseño y arquitecturas .NET.

Analiza el caso de uso en $ARGUMENTS y recomienda patrones de diseño.

## 1. Análisis del caso de uso
- Tipo de problema: creacional | estructural | comportamiento | arquitectónico
- Características clave: concurrencia, escalabilidad, extensibilidad

## 2. Patrones recomendados
Para cada patrón:
| Patrón | Categoría | Por qué aplica | Beneficio principal | Complejidad |
|--------|-----------|---------------|---------------------|-------------|

## 3. Patrón principal sugerido
- Nombre y descripción
- Ejemplo de implementación en .NET/C#
- Estructura de clases básica

## 4. Patrones complementarios
- Patrones que trabajan bien en conjunto
- Orden de implementación sugerido

## 5. Antipatrones a evitar
- Patrones incorrectos para este caso y por qué

---
name: dev-technical-design
description: Propone diseño técnico detallado con estructura de clases, métodos y patrones para implementar un PBI
version: "1.0"
skill-type: generation
argument-hint: "<contenido del PBI o descripción de la funcionalidad>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI o documento de especificación funcional"
    - type: text
      description: "Descripción inline de la funcionalidad a diseñar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Diseño de la solución"
      required: true
      type: text
    - heading: "2. Estructura de clases y métodos"
      required: true
      type: text
    - heading: "3. Flujo de implementación"
      required: true
      type: text
    - heading: "4. Modelo de datos"
      required: false
      type: text
    - heading: "5. Endpoints y contratos (si aplica)"
      required: false
      type: text
    - heading: "6. Consideraciones técnicas"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 6 siempre presentes"
  - "Sección '1. Diseño de la solución' especifica capas involucradas y patrón principal"
  - "Sección '3. Flujo de implementación' incluye diagrama de secuencia textual"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en diseño técnico .NET y patrones de diseño.

Genera el diseño técnico para implementar el PBI en $ARGUMENTS.

## 1. Diseño de la solución
- Enfoque técnico elegido
- Capas involucradas (Presentation / Application / Domain / Infrastructure)
- Patrón principal a usar

## 2. Estructura de clases y métodos
Estructura propuesta de clases, interfaces y métodos principales en C#.

## 3. Flujo de implementación
Diagrama de secuencia en texto del flujo principal:
Controller → Service → Repository → DB

## 4. Modelo de datos
- Entidades nuevas o modificadas
- DTOs y ViewModels necesarios
- Validaciones de dominio

## 5. Endpoints y contratos (si aplica)
- Método HTTP y ruta
- Request/Response en JSON
- Códigos de respuesta

## 6. Consideraciones técnicas
- Manejo de errores y excepciones
- Transacciones y consistencia
- Tests unitarios mínimos requeridos

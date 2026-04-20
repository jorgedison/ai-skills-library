---
name: dev-tech-docs-generator
description: Genera documentación técnica de código y cambios del sprint incluyendo APIs, README y changelog
version: "1.0"
skill-type: generation
argument-hint: "<código, diff o descripción de los cambios realizados>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .diff, .md]
      description: "Código fuente o diff de los cambios del sprint"
    - type: text
      description: "Descripción de los cambios realizados"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen de cambios"
      required: true
      type: text
    - heading: "2. Documentación de API (si aplica)"
      required: false
      type: table
      columns: [Endpoint, Método, Descripción, Request, Response, Auth]
    - heading: "3. README / Guía de uso"
      required: true
      type: text
    - heading: "4. Changelog"
      required: true
      type: text
    - heading: "5. Decisiones técnicas documentadas"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 3 y 4 siempre presentes"
  - "Sección '4. Changelog' usa formato estándar: Added / Changed / Fixed"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en documentación técnica de software.

Genera la documentación técnica para los cambios en $ARGUMENTS.

## 1. Resumen de cambios
- Funcionalidades agregadas/modificadas
- Módulos afectados
- Versión / Sprint

## 2. Documentación de API (si aplica)
| Endpoint | Método | Descripción | Request | Response | Auth |
|---------|--------|------------|---------|---------|------|

## 3. README / Guía de uso
Descripción técnica, configuración y ejemplos de uso.

## 4. Changelog
Cambios en formato estándar: Added / Changed / Fixed.

## 5. Decisiones técnicas documentadas
- Decisiones técnicas tomadas durante el desarrollo
- Alternativas consideradas y descartadas

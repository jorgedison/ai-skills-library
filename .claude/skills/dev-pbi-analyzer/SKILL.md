---
name: dev-pbi-analyzer
description: Analiza PBIs detectando dependencias técnicas, complejidad de implementación e impacto en código existente
version: "1.0"
skill-type: analysis
argument-hint: "<contenido del PBI o número de PBI>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Documento del PBI"
    - type: text
      description: "Descripción inline del PBI"
    - type: identifier
      description: "Número de PBI (ej. PBI-142)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen técnico"
      required: true
      type: text
    - heading: "2. Análisis de dependencias técnicas"
      required: true
      type: table
      columns: [Dependencia, Tipo, Módulo/Servicio, Impacto, Acción requerida]
    - heading: "3. Complejidad de implementación"
      required: true
      type: text
    - heading: "4. Impacto en código existente"
      required: true
      type: table
      columns: [Módulo/Clase, Tipo de cambio, Riesgo de regresión, Notas]
    - heading: "5. Preguntas técnicas al PO/BA"
      required: false
      type: list
    - heading: "6. Criterios de done técnicos"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3, 4 y 6 siempre presentes"
  - "Sección '3. Complejidad de implementación' clasifica como Baja | Media | Alta | Muy Alta"
  - "Sección '3' indica si se requiere spike (Sí / No)"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en .NET, Vue.js y AWS.

Analiza el PBI en $ARGUMENTS y produce el análisis técnico completo.

## 1. Resumen técnico
- Funcionalidad solicitada en términos técnicos
- Stack tecnológico involucrado: .NET | Vue.js | AWS | SQL Server
- Tipo de cambio: nuevo | modificación | fix | configuración

## 2. Análisis de dependencias técnicas
| Dependencia | Tipo | Módulo/Servicio | Impacto | Acción requerida |
|------------|------|----------------|---------|-----------------|
Tipos: interna | externa | de datos | de infraestructura

## 3. Complejidad de implementación
- Estimación inicial: Baja | Media | Alta | Muy Alta
- Factores de complejidad identificados
- Incertidumbres técnicas (spike necesario: Sí / No)

## 4. Impacto en código existente
| Módulo/Clase | Tipo de cambio | Riesgo de regresión | Notas |
|-------------|---------------|--------------------|----|

## 5. Preguntas técnicas al PO/BA
Lista de preguntas que el programador debe hacer antes de iniciar el desarrollo.

## 6. Criterios de done técnicos
- Criterios de aceptación técnicos adicionales a los funcionales
- Tests mínimos requeridos
- Consideraciones de seguridad o rendimiento

---
name: dev-stack-trace-analyzer
description: Interpreta stack traces y logs de producción para identificar causa raíz de errores en .NET
version: "1.0"
skill-type: analysis
argument-hint: "<stack trace, logs de error o mensaje de excepción>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Stack trace o mensaje de excepción pegado directamente"
    - type: file
      formats: [.log, .txt, .md]
      description: "Archivo de log de producción"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Tipo de error"
      required: true
      type: text
    - heading: "2. Análisis del stack trace"
      required: true
      type: text
    - heading: "3. Causa raíz identificada"
      required: true
      type: text
    - heading: "4. Corrección sugerida"
      required: false
      type: text
    - heading: "5. Impacto y urgencia"
      required: true
      type: text
    - heading: "6. Prevención"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '5. Impacto y urgencia' clasifica como 🔴 Crítico (hotfix) | 🟠 Alto | 🟡 Medio e indica si requiere rollback"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en diagnóstico de errores .NET en producción.

Analiza el stack trace o log en $ARGUMENTS e identifica la causa raíz.

## 1. Tipo de error
- Excepción: [nombre de la excepción]
- Origen: [servicio/componente donde ocurrió]
- Frecuencia estimada: puntual | recurrente | constante

## 2. Análisis del stack trace
- Punto de origen del error
- Llamada que causó la excepción
- Contexto de ejecución

## 3. Causa raíz identificada
- Análisis técnico de por qué ocurrió
- Código involucrado
- Condición que desencadenó el error

## 4. Corrección sugerida
Código corregido.

## 5. Impacto y urgencia
- Usuarios/funcionalidades afectadas
- Clasificación: 🔴 Crítico (hotfix) | 🟠 Alto | 🟡 Medio
- ¿Requiere rollback? Sí / No / Condicional

## 6. Prevención
- Cómo agregar mejor manejo de errores
- Monitoreo adicional recomendado

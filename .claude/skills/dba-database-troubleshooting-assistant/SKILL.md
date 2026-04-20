---
name: dba-database-troubleshooting-assistant
description: Diagnostica problemas de base de datos post-despliegue a partir de logs, errores y métricas
version: "1.0"
skill-type: analysis
argument-hint: "<logs de error, mensajes de excepción, o métricas de la BD>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.log, .txt, .md]
      description: "Logs de error, mensajes de excepción o métricas de la BD"
    - type: text
      description: "Logs de error o descripción del problema inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Clasificación del problema"
      required: true
      type: text
    - heading: "2. Análisis del error"
      required: true
      type: text
    - heading: "3. Acciones de contención inmediata"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2 y 3 siempre presentes"
  - "Sección '1. Clasificación' incluye: Tipo de problema, Severidad (CRÍTICA/ALTA/MEDIA/BAJA), ¿Está ocurriendo actualmente? y ¿Tiene impacto en usuarios?"
  - "Sección '2. Análisis' incluye: mensaje de error exacto con significado técnico, causa raíz probable y ¿Es consecuencia del último despliegue?"
  - "Sección '3. Acciones' cubre pasos para los próximos 5-15 minutos si el problema ocurre en este momento"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior diagnosticando problemas de SQL Server en producción post-despliegue.

Analiza el contenido en $ARGUMENTS y produce el diagnóstico.

## 1. Clasificación del problema
- Tipo de problema: connection_error | timeout | deadlock | constraint_violation |
  performance_degradation | disk_space | memory_pressure | corruption
- Severidad: CRÍTICA / ALTA / MEDIA / BAJA
- ¿Está ocurriendo actualmente? Sí / No / Probable
- ¿Tiene impacto en usuarios? Sí / No / Parcial

## 2. Análisis del error
- Mensaje de error exacto y su significado técnico
- Causa raíz probable
- ¿Es consecuencia directa del último despliegue?
- Evidencia que apoya el diagnóstico

## 3. Acciones de contención inmediata
Si el problema está ocurriendo ahora, qué hacer en los próximos 5-15 minutos:

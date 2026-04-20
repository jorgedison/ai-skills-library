---
name: ops-incident-rca
description: Analiza incidentes de producción cruzando logs, métricas y eventos para generar causa raíz y post-mortem
version: "1.0"
skill-type: analysis
argument-hint: "<descripción del incidente> [logs y métricas del período]"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.log, .txt, .md, .json]
      description: "Descripción del incidente, logs y métricas del período"
    - type: text
      description: "Descripción del incidente inline con logs y métricas"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen Ejecutivo"
      required: true
      type: text
    - heading: "2. Línea de Tiempo"
      required: true
      type: table
      columns: [Hora, Evento, Fuente]
    - heading: "3. Causa Raíz"
      required: true
      type: text
    - heading: "4. Impacto"
      required: true
      type: text
    - heading: "5. Acciones de Mitigación Tomadas"
      required: true
      type: text
    - heading: "6. Acciones Correctivas (con responsable y fecha)"
      required: true
      type: text
    - heading: "7. Lecciones Aprendidas"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 7 siempre presentes"
  - "Sección '1. Resumen Ejecutivo' incluye: descripción en 3 líneas y Severidad (SEV1/SEV2/SEV3)"
  - "Sección '3. Causa Raíz' incluye: causa raíz técnica, causa raíz sistémica y factores contribuyentes"
  - "Sección '6. Acciones Correctivas' detalla: corrección técnica, mejoras de monitoreo y mejoras de proceso — cada una con responsable y fecha"
  - "Output escrito en español con secciones numeradas"
---

Analiza el incidente de producción y genera un análisis completo de causa raíz (RCA).

**Estructura del RCA:**

**1. Resumen Ejecutivo**
- Descripción en 3 líneas (qué pasó, cuándo, impacto)
- Severidad: SEV1 / SEV2 / SEV3

**2. Línea de Tiempo**
| Hora | Evento | Fuente |
|---|---|---|

**3. Causa Raíz**
- Causa raíz técnica (la falla directa)
- Causa raíz sistémica (por qué fue posible que ocurriera)
- Factores contribuyentes

**4. Impacto**
- Duración del incidente
- Usuarios / transacciones afectadas
- SLA impactado

**5. Acciones de Mitigación Tomadas**
- Qué se hizo para restaurar el servicio

**6. Acciones Correctivas (con responsable y fecha)**
- Corrección técnica
- Mejoras de monitoreo
- Mejoras de proceso

**7. Lecciones Aprendidas**

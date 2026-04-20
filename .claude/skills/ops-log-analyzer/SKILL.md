---
name: ops-log-analyzer
description: Analiza logs de CloudWatch, EKS o Lambda e interpreta errores con causa raíz y acciones sugeridas
version: "1.0"
skill-type: analysis
argument-hint: "<logs a analizar> [contexto del incidente]"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.log, .txt, .json]
      description: "Logs de CloudWatch, EKS o Lambda"
    - type: text
      description: "Logs o mensajes de error inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del Incidente"
      required: true
      type: text
    - heading: "2. Errores Identificados"
      required: true
      type: table
      columns: [Timestamp, Servicio, Error, Frecuencia, Severidad]
    - heading: "3. Correlación de Eventos"
      required: true
      type: text
    - heading: "4. Causa Raíz Probable"
      required: true
      type: text
    - heading: "5. Impacto en Usuarios/Sistema"
      required: true
      type: text
    - heading: "6. Acciones Recomendadas"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 6 siempre presentes"
  - "Sección '1. Resumen del Incidente' incluye: período afectado, servicios involucrados y severidad aparente"
  - "Sección '4. Causa Raíz Probable' incluye: hipótesis principal con evidencia en logs e hipótesis alternativas"
  - "Sección '6. Acciones Recomendadas' clasifica en: Inmediatas (mitigación), Correctivas (fix) y Preventivas (evitar recurrencia)"
  - "Output escrito en español con secciones numeradas"
---

Analiza los logs proporcionados y entrega:

**1. Resumen del Incidente**
- Período afectado
- Servicios involucrados
- Severidad aparente

**2. Errores Identificados**
| Timestamp | Servicio | Error | Frecuencia | Severidad |
|---|---|---|---|---|

**3. Correlación de Eventos**
- Secuencia temporal de errores
- Relación causa-efecto entre servicios

**4. Causa Raíz Probable**
- Hipótesis principal con evidencia en los logs
- Hipótesis alternativas

**5. Impacto en Usuarios/Sistema**
- Funcionalidades afectadas
- Transacciones fallidas (si se puede estimar)

**6. Acciones Recomendadas**
- Inmediatas (mitigación)
- Correctivas (fix)
- Preventivas (evitar recurrencia)

---
name: ops-observability-advisor
description: Valida y genera configuración de monitoreo, logs y alertas para un servicio antes del despliegue
version: "1.0"
skill-type: advisory
argument-hint: "<nombre del servicio> <tipo: api | worker | lambda | eks-service>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: text
      description: "Nombre del servicio y tipo (api | worker | lambda | eks-service)"
    - type: file
      formats: [.yaml, .yml, .json, .md]
      description: "Configuración actual del servicio"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Métricas a verificar (CloudWatch)"
      required: true
      type: checklist
    - heading: "Logs"
      required: true
      type: checklist
    - heading: "Alertas"
      required: true
      type: checklist

acceptance-criteria:
  - "Secciones 'Métricas a verificar (CloudWatch)', 'Logs' y 'Alertas' siempre presentes"
  - "Output incluye gaps detectados en la configuración de observabilidad actual"
  - "Output incluye CloudFormation para los recursos de monitoreo faltantes"
  - "Sección 'Alertas' verifica: SNS topic, destinatarios correctos por ambiente e integración con Zabbix"
  - "Output escrito en español"
---

Evalúa la configuración de observabilidad del servicio y genera las configuraciones faltantes.

**Métricas a verificar (CloudWatch):**
- Latencia P50/P95/P99 con alarma configurada
- Tasa de errores (5xx) con umbral definido
- CPU y memoria con límites por tipo de recurso
- Profundidad de cola SQS (si aplica)
- Invocaciones Lambda con errores y throttles

**Logs:**
- Log group creado con retención configurada
- Log format estructurado (JSON)
- Patrones de búsqueda de errores configurados

**Alertas:**
- SNS topic para notificaciones
- Destinatarios correctos por ambiente
- Integración con Zabbix para alertas de infraestructura

Entrega: gaps detectados + CloudFormation para los recursos de monitoreo faltantes.

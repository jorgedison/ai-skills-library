---
name: ops-metrics-analyzer
description: Analiza métricas de CloudWatch y Zabbix detectando anomalías, tendencias y degradaciones de servicio
version: "1.0"
skill-type: analysis
argument-hint: "<métricas a analizar> [período de tiempo]"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.json, .csv, .txt, .md]
      description: "Métricas de CloudWatch o Zabbix con período de tiempo"
    - type: text
      description: "Métricas y período inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Evaluación del estado del servicio"
      required: true
      type: text

acceptance-criteria:
  - "Sección 'Evaluación del estado del servicio' siempre presente"
  - "Análisis cubre métricas según tipo: EKS/EC2 (CPU, memoria, red I/O), Lambda (duración, errores, throttles), RDS (CPU, connections, IOPS), API Gateway (4xx/5xx, latencia P50/P95/P99), SQS (mensajes, oldest message age, DLQ)"
  - "Detecta: picos anómalos, tendencias de crecimiento, violaciones de SLA y saturación inminente"
  - "Output escrito en español"
---

Analiza las métricas proporcionadas y entrega una evaluación del estado del servicio.

**Métricas a analizar según tipo de servicio:**

*EKS/EC2:* CPU, memoria, red I/O, disk I/O, pod restarts
*Lambda:* duración, errores, throttles, concurrencia, cold starts
*RDS:* CPU, connections, read/write IOPS, free storage, replication lag
*API Gateway:* 4xx/5xx rate, latencia P50/P95/P99, request count
*SQS:* mensajes en cola, oldest message age, DLQ depth

Detecta: picos anómalos, tendencias de crecimiento, violaciones de SLA, saturación inminente.

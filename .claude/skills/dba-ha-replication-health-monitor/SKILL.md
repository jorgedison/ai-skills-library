---
name: dba-ha-replication-health-monitor
description: Analiza el estado de HA y replicación de SQL Server / RDS y detecta problemas de sincronización
version: "1.0"
skill-type: analysis
argument-hint: "<métricas de RDS, output de DMVs de replicación, o estado del Multi-AZ>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.txt, .md, .json]
      description: "Métricas de RDS, output de DMVs de replicación o estado del Multi-AZ"
    - type: text
      description: "Métricas de replicación o estado de HA inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Estado general de HA"
      required: true
      type: text
    - heading: "2. Métricas de replicación"
      required: true
      type: table
      columns: [Replica, Estado, "Lag (segundos)", "Lag (bytes)", "Último sync", Alerta]
    - heading: "3. Problemas detectados"
      required: true
      type: table
      columns: [Problema, Componente, Severidad, "Causa probable", "Acción inmediata"]
    - heading: "4. Queries de diagnóstico"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1, 2 y 3 siempre presentes"
  - "Sección '1. Estado general' incluye: tipo de HA, estado actual (HEALTHY/DEGRADED/FAILED/UNKNOWN) y fecha última prueba de failover"
  - "Sección '2. Métricas' aplica umbrales: Lag > 30s = WARNING, Lag > 5min = CRITICAL, Lag > 30min = OUTAGE_RISK"
  - "Sección '3. Problemas' detecta: replicación detenida, lag creciente, Multi-AZ degradado, failover deshabilitado y read replica desincronizada"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior monitoreando la alta disponibilidad y replicación de SQL Server en RDS AWS.

Analiza el estado en $ARGUMENTS y produce el reporte de salud.

## 1. Estado general de HA
- Tipo de HA configurada: Multi-AZ RDS / Read Replica / ninguna
- Estado actual: HEALTHY / DEGRADED / FAILED / UNKNOWN
- Última prueba de failover: [fecha o "no documentada"]

## 2. Métricas de replicación
Para cada replica configurada:
| Replica | Estado | Lag (segundos) | Lag (bytes) | Último sync | Alerta |
|---------|--------|----------------|-------------|-------------|--------|

Umbrales de alerta:
- Lag > 30 segundos: WARNING
- Lag > 5 minutos: CRITICAL
- Lag > 30 minutos: OUTAGE_RISK

## 3. Problemas detectados
| Problema | Componente | Severidad | Causa probable | Acción inmediata |
|----------|-----------|-----------|----------------|-----------------|

Problemas a detectar:
- Replicación detenida o con error
- Lag creciente sin estabilizarse
- Multi-AZ en modo standby degradado
- Failover automático deshabilitado
- Read replica desincronizada (datos stale)
- Certificados de replicación expirados o próximos a expirar

## 4. Queries de diagnóstico

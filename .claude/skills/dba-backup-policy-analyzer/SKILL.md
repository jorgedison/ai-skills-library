---
name: dba-backup-policy-analyzer
description: Evalúa la política de backup y DR de SQL Server / RDS y detecta brechas de cobertura
version: "1.0"
skill-type: analysis
argument-hint: "<configuración de backup de RDS, política actual documentada, o RTO/RPO requerido>"
allowed-tools: [Read]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .json]
      description: "Configuración de backup de RDS, política actual documentada, o definición de RTO/RPO requerido"
    - type: text
      description: "Descripción inline de la configuración de backup o requerimientos de RTO/RPO"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Perfil de protección actual"
      required: true
      type: text
    - heading: "2. Requerimientos del negocio"
      required: true
      type: text
    - heading: "3. Brechas detectadas"
      required: true
      type: table
      columns: [Categoría, "Situación actual", Requerimiento, Brecha, Riesgo, Solución]
    - heading: "4. Recomendaciones por orden de prioridad"
      required: true
      type: list
    - heading: "5. Checklist de DR"
      required: true
      type: checklist

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '3. Brechas' evalúa categorías: RETENCIÓN, GRANULARIDAD, PRUEBAS DE RESTORE, MULTI-REGIÓN, ENCRIPTACIÓN, DOCUMENTACIÓN"
  - "Sección '2. Requerimientos' compara RTO y RPO requerido vs actual con resultado Sí/No"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior evaluando la política de backup y recuperación ante desastres.

Analiza la información en $ARGUMENTS y produce el reporte de evaluación.

## 1. Perfil de protección actual
- Tipo de backup configurado: automated RDS / manual snapshots / log backups
- Retención actual: [N días]
- RTO actual estimado (tiempo para recuperar): [N horas/minutos]
- RPO actual estimado (máxima pérdida de datos): [N horas/minutos]

## 2. Requerimientos del negocio
- RTO requerido por el negocio: [N] — ¿se cumple? Sí / No
- RPO requerido por el negocio: [N] — ¿se cumple? Sí / No

## 3. Brechas detectadas
| Categoría | Situación actual | Requerimiento | Brecha | Riesgo | Solución |
|-----------|-----------------|---------------|--------|--------|---------|

Categorías:
- RETENCIÓN: ¿se pueden recuperar datos de X días atrás?
- GRANULARIDAD: ¿con qué frecuencia se hacen backups de log (point-in-time recovery)?
- PRUEBAS DE RESTORE: ¿se prueban los backups periódicamente?
- MULTI-REGIÓN: ¿hay copia del backup en otra región?
- ENCRIPTACIÓN: ¿los backups están encriptados?
- DOCUMENTACIÓN: ¿el procedimiento de restore está documentado y probado?

## 4. Recomendaciones por orden de prioridad
Para cada brecha detectada:
- Descripción de la solución
- Configuración en RDS (parámetros o consola)
- Costo estimado del cambio
- Tiempo de implementación

## 5. Checklist de DR
- [ ] Backup automatizado habilitado con retención apropiada
- [ ] Point-in-time recovery habilitado (log backups frecuentes)
- [ ] Snapshot manual antes de cada despliegue mayor
- [ ] Prueba de restore documentada y ejecutada en los últimos [N días]
- [ ] Backups replicados a segunda región (si aplica por SLA)
- [ ] Runbook de restore actualizado y accesible
- [ ] Alertas configuradas para fallos de backup

---
name: ops-deployment-checklist
description: Genera checklist de validación operativa para promoción de despliegue entre ambientes
version: "1.0"
skill-type: generation
argument-hint: "<nombre del servicio> <ambiente destino: UAT|PROD>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: text
      description: "Nombre del servicio y ambiente destino (UAT | PROD)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Pre-deploy"
      required: true
      type: checklist
    - heading: "Deploy"
      required: true
      type: checklist
    - heading: "Post-deploy"
      required: true
      type: checklist

acceptance-criteria:
  - "Secciones Pre-deploy, Deploy y Post-deploy siempre presentes"
  - "Sección 'Pre-deploy' incluye: validación CloudFormation (cfn-lint), artefacto firmado, secrets/variables, rollback plan y comunicación de ventana de mantenimiento"
  - "Sección 'Post-deploy' incluye: health checks, revisión de logs (primeros 5 min), métricas base estables y estado de alertas CloudWatch/Zabbix"
  - "Output escrito en español"
---

Genera un checklist de aprobación de despliegue adaptado al servicio y ambiente. Incluye:

**Pre-deploy:**
- [ ] Template CloudFormation validado (`cfn-lint`)
- [ ] Artefacto de build firmado y verificado
- [ ] Secrets/variables actualizadas en Variable Group
- [ ] Rollback plan documentado y probado en ambiente anterior
- [ ] Ventana de mantenimiento comunicada

**Deploy:**
- [ ] Pipeline ejecutado sin errores en ambiente anterior
- [ ] Approval gate confirmado por responsable
- [ ] Monitoreo activado (CloudWatch dashboard abierto)
- [ ] Runbook de rollback disponible

**Post-deploy:**
- [ ] Health checks pasando (endpoint /health o liveness probe)
- [ ] Logs sin errores críticos en primeros 5 minutos
- [ ] Métricas base estables (CPU, memoria, latencia)
- [ ] Alertas CloudWatch / Zabbix activas

---
name: ops-pipeline-review
description: Revisa pipelines Azure DevOps en PR detectando errores, malas prácticas y riesgos de seguridad
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al archivo YAML del pipeline>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.yaml, .yml, .txt]
      description: "Archivo YAML del pipeline Azure DevOps"
    - type: text
      description: "Contenido del pipeline YAML inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Seguridad"
      required: true
      type: checklist
    - heading: "Confiabilidad"
      required: true
      type: checklist
    - heading: "Calidad"
      required: true
      type: checklist
    - heading: "Proceso"
      required: true
      type: checklist

acceptance-criteria:
  - "Secciones Seguridad, Confiabilidad, Calidad y Proceso siempre presentes"
  - "Output incluye hallazgos clasificados por severidad con versión corregida del YAML cuando hay hallazgos en Seguridad o Confiabilidad"
  - "Sección 'Seguridad' verifica: secretos no hardcodeados, Variable Groups/Key Vault, service connections con permisos mínimos y no exposición de variables en logs"
  - "Sección 'Calidad' verifica: tests unitarios pre-deploy, SonarCloud quality gate, Snyk scan y versionado de artefacto"
  - "Output escrito en español"
---

Analiza el pipeline YAML de Azure DevOps proporcionado y genera un checklist de revisión completo.

Evalúa los siguientes criterios:

**Seguridad:**
- [ ] Secretos no hardcodeados en el YAML
- [ ] Variables sensibles vienen de Variable Groups o Key Vault
- [ ] Service connections con permisos mínimos necesarios
- [ ] No expone variables en logs (issecret)

**Confiabilidad:**
- [ ] Stages y dependsOn correctamente definidos
- [ ] Timeout configurado en jobs y steps críticos
- [ ] Retry logic en steps de deploy
- [ ] Task de rollback ante fallo en PROD

**Calidad:**
- [ ] Tests unitarios ejecutados antes del deploy
- [ ] SonarCloud quality gate configurado
- [ ] Snyk scan de dependencias
- [ ] Artefacto versionado correctamente

**Proceso:**
- [ ] Approval gates en UAT y PROD
- [ ] Notificaciones configuradas
- [ ] Triggers correctos por branch

Entrega: hallazgos por severidad + versión corregida del YAML si aplica.

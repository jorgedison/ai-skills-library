---
name: ops-iac-generator
description: Genera templates CloudFormation para recursos AWS con parámetros por ambiente y outputs entre stacks
version: "1.0"
skill-type: generation
argument-hint: "<recurso AWS a crear> [ambiente QA|UAT|PROD]"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: text
      description: "Recurso o conjunto de recursos AWS a crear y ambiente destino"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Template CloudFormation generado"
      required: true
      type: text

acceptance-criteria:
  - "Sección 'Template CloudFormation generado' siempre presente con YAML CloudFormation válido"
  - "Template incluye Parameters para variación por ambiente (QA/UAT/PROD)"
  - "Template aplica tagging mandatorio: Environment, Project, ManagedBy, Owner"
  - "Template exporta ARNs y nombres en Outputs con !ImportValue para consumo cross-stack"
  - "Template usa Conditions para variaciones entre ambientes y no contiene credenciales hardcodeadas"
  - "Cada sección del template incluye comentario explicando las decisiones de diseño"
---

Genera un template CloudFormation para el recurso o conjunto de recursos solicitado. Aplica:

- **Parametrización:** variables separadas por ambiente (QA / UAT / PROD) usando Parameters
- **Tagging mandatorio:** Environment, Project, ManagedBy, Owner
- **Outputs:** exporta ARNs y nombres para consumo de otros stacks con `!ImportValue`
- **Condiciones:** usa Conditions para variaciones entre ambientes
- **Seguridad:** sin credenciales hardcodeadas, IAM con least privilege, VPC correctamente configurada

Incluye comentario en cada sección del template explicando las decisiones de diseño.

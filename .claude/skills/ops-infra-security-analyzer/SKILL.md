---
name: ops-infra-security-analyzer
description: Analiza templates CloudFormation y configuraciones AWS detectando vulnerabilidades de seguridad antes del despliegue
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al template CloudFormation o configuración de servicio>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.yaml, .yml, .json, .md, .txt]
      description: "Template CloudFormation o configuración de servicio AWS"
    - type: text
      description: "Configuración de infraestructura inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "IAM"
      required: true
      type: text
    - heading: "Red"
      required: true
      type: text
    - heading: "Datos"
      required: true
      type: text
    - heading: "Cómputo"
      required: true
      type: text

acceptance-criteria:
  - "Secciones IAM, Red, Datos y Cómputo siempre presentes"
  - "Cada hallazgo clasificado como: CRÍTICO / ALTO / MEDIO / BAJO"
  - "Sección 'IAM' detecta: roles con wildcard (*) en Action o Resource, políticas inline y cross-account trust mal configurado"
  - "Sección 'Red' detecta: security groups con 0.0.0.0/0 en puertos sensibles (22, 3389, 1433, 5432) y subnets públicas con recursos privados"
  - "Output escrito en español"
---

Realiza un análisis de seguridad de la infraestructura antes del despliegue. Evalúa:

**IAM:**
- Roles con `*` en Action o Resource
- Políticas inline vs managed
- Cross-account trust mal configurado

**Red:**
- Security groups con 0.0.0.0/0 en puertos sensibles (22, 3389, 1433, 5432)
- Subnets públicas con recursos que deberían ser privados
- NACLs permisivas

**Datos:**
- Buckets S3 con acceso público
- RDS sin encryption at rest
- DynamoDB sin encryption
- Snapshots públicas

**Cómputo:**
- EC2 con IMDSv1 habilitado
- Lambda con permisos excesivos
- EKS con API server público sin restricción de CIDRs

Clasifica: CRÍTICO / ALTO / MEDIO / BAJO

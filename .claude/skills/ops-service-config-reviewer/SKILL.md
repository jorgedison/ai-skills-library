---
name: ops-service-config-reviewer
description: Revisa configuraciones de servicios AWS y detecta problemas de seguridad, configuración o naming
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al template CloudFormation o archivo de configuración>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.yaml, .yml, .json, .md, .txt]
      description: "Template CloudFormation o archivo de configuración de servicio"
    - type: text
      description: "Configuración inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Seguridad"
      required: true
      type: text
    - heading: "Naming conventions"
      required: true
      type: text
    - heading: "Configuración"
      required: true
      type: text
    - heading: "Costos"
      required: true
      type: text

acceptance-criteria:
  - "Secciones Seguridad, Naming conventions, Configuración y Costos siempre presentes"
  - "Cada hallazgo clasificado como: BLOQUEANTE / ADVERTENCIA / MEJORA"
  - "Sección 'Seguridad' detecta: IAM con permisos excesivos, security groups 0.0.0.0/0, secretos hardcodeados y buckets S3 públicos"
  - "Sección 'Costos' evalúa: instancias sobredimensionadas, falta de Auto Scaling y retención de logs excesiva"
  - "Output escrito en español"
---

Analiza la configuración del servicio cloud proporcionada. Evalúa:

- **Seguridad:** IAM roles con permisos excesivos, security groups abiertos (0.0.0.0/0), secretos hardcodeados, buckets S3 públicos
- **Naming conventions:** recursos sin tags, nombres sin ambiente explícito
- **Configuración:** parámetros con valores por defecto inseguros, timeouts no configurados, logging deshabilitado
- **Costos:** tipos de instancia sobredimensionados, recursos sin Auto Scaling, retención de logs excesiva

Clasifica cada hallazgo: BLOQUEANTE / ADVERTENCIA / MEJORA

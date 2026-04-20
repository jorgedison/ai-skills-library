---
name: ops-infra-impact-analyzer
description: Analiza un PBI e identifica dependencias de infraestructura en AWS y Azure DevOps
version: "1.0"
skill-type: analysis
argument-hint: "<PBI title> | <PBI description>"
allowed-tools: [Read, Grep, Bash]

input:
  accepts:
    - type: text
      description: "Título o descripción del PBI a analizar"
    - type: file
      formats: [.md, .txt]
      description: "Contenido del PBI"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del PBI"
      required: true
      type: text
    - heading: "2. Dependencias de Infraestructura Detectadas"
      required: true
      type: table
      columns: ["Servicio AWS", "Tipo de cambio", Justificación]
    - heading: "3. Impacto en Pipeline CI/CD"
      required: true
      type: text
    - heading: "4. Cambios en CloudFormation"
      required: true
      type: text
    - heading: "5. Estimación de Esfuerzo DevOps"
      required: true
      type: text
    - heading: "6. Riesgos Identificados"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '2. Dependencias' clasifica cada servicio AWS como: Nuevo / Modificar / Sin cambio"
  - "Sección '3. Impacto en Pipeline' detalla: etapas afectadas, variables/secretos nuevos y ambientes impactados (QA/UAT/PROD)"
  - "Sección '5. Estimación' incluye: Alto/Medio/Bajo con justificación y tareas DevOps a crear en Azure DevOps Boards"
  - "Output escrito en español con secciones numeradas"
---

Lee el PBI proporcionado y evalúa el impacto en la infraestructura existente. Considera el stack: AWS (CloudFormation, EKS, Lambda, RDS, DynamoDB, EC2), Azure DevOps Pipelines.

Entrega el análisis en este formato:

**1. Resumen del PBI**
- Funcionalidad solicitada y alcance técnico inferido

**2. Dependencias de Infraestructura Detectadas**
| Servicio AWS | Tipo de cambio | Justificación |
|---|---|---|
| ... | Nuevo / Modificar / Sin cambio | ... |

**3. Impacto en Pipeline CI/CD**
- Etapas afectadas (build, test, deploy)
- Variables o secretos nuevos necesarios
- Ambientes impactados (QA / UAT / PROD)

**4. Cambios en CloudFormation**
- Templates a crear o modificar
- Recursos nuevos (stacks, nested stacks)
- Parámetros nuevos por ambiente

**5. Estimación de Esfuerzo DevOps**
- Alto / Medio / Bajo con justificación
- Tareas DevOps a crear en Azure DevOps Boards

**6. Riesgos Identificados**
- Dependencias con otros servicios o equipos
- Cambios en red, IAM o seguridad

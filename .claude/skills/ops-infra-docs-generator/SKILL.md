---
name: ops-infra-docs-generator
description: Genera documentación técnica de arquitectura e infraestructura a partir de templates CloudFormation y configuraciones
version: "1.0"
skill-type: generation
argument-hint: "<ruta a templates CloudFormation o descripción de la arquitectura>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.yaml, .yml, .json, .md, .txt]
      description: "Templates CloudFormation o descripción de la arquitectura"
    - type: text
      description: "Descripción inline de la arquitectura e infraestructura"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen de Arquitectura"
      required: true
      type: text
    - heading: "2. Inventario de Recursos"
      required: true
      type: table
      columns: [Recurso, "Tipo AWS", Ambiente, Propósito]
    - heading: "3. Configuración por Ambiente"
      required: true
      type: table
      columns: [Parámetro, QA, UAT, PROD]
    - heading: "4. Flujos de Datos"
      required: true
      type: text
    - heading: "5. Seguridad"
      required: true
      type: text
    - heading: "6. Runbooks"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 6 siempre presentes"
  - "Sección '1. Resumen de Arquitectura' incluye diagrama textual (ASCII o Mermaid) de los componentes"
  - "Sección '4. Flujos de Datos' cubre: flujo de requests y flujo de eventos (SQS, DynamoDB Streams, EventBridge)"
  - "Sección '6. Runbooks' incluye: Deploy (comandos paso a paso), Rollback (procedimiento) y Troubleshooting común"
  - "Output escrito en español con secciones numeradas"
---

Lee los templates CloudFormation y configuraciones proporcionadas y genera documentación técnica completa.

**Estructura del documento generado:**

**1. Resumen de Arquitectura**
- Diagrama textual (ASCII o Mermaid) de los componentes
- Stack tecnológico utilizado

**2. Inventario de Recursos**
| Recurso | Tipo AWS | Ambiente | Propósito |
|---|---|---|---|

**3. Configuración por Ambiente**
| Parámetro | QA | UAT | PROD |
|---|---|---|---|

**4. Flujos de Datos**
- Flujo de requests (frontend → API → BD)
- Flujo de eventos (SQS, DynamoDB Streams, EventBridge)

**5. Seguridad**
- Roles IAM y sus permisos
- Security groups y reglas de red

**6. Runbooks**
- Deploy: comandos paso a paso
- Rollback: procedimiento
- Troubleshooting común

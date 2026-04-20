---
name: ops-serverless-template-generator
description: Genera templates CloudFormation para funciones Lambda con recursos asociados según el caso de uso
version: "1.0"
skill-type: generation
argument-hint: "<descripción de la función Lambda y sus triggers>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: text
      description: "Descripción de la función Lambda y sus triggers"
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
  - "Template incluye: Lambda Function con runtime/handler/memory/timeout, IAM Role con least privilege y trigger configurado (API Gateway / SQS / DynamoDB Streams / EventBridge / S3)"
  - "Variables de entorno vía SSM Parameter Store o Secrets Manager (sin credenciales hardcodeadas)"
  - "Template aplica naming convention: [AppName]-[FunctionName]-[Ambiente] e incluye Outputs para referencia cruzada"
---

Genera un template CloudFormation completo para la función Lambda descrita. Incluye:

- Lambda Function con runtime, handler, memory y timeout adecuados
- IAM Role con permisos mínimos necesarios (least privilege)
- Trigger configurado (API Gateway, SQS, DynamoDB Streams, EventBridge, S3)
- Variables de entorno usando SSM Parameter Store o Secrets Manager
- CloudWatch Log Group con retención configurada
- Outputs para referencia cruzada entre stacks

Aplica naming convention: `[AppName]-[FunctionName]-[Ambiente]`

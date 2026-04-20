---
name: ops-pipeline-generator
description: Genera pipelines Azure DevOps YAML para build, test y deploy según el tipo de aplicación
version: "1.0"
skill-type: generation
argument-hint: "<tipo: dotnet-api | vuejs-frontend | lambda | eks-service> <ambiente: QA|UAT|PROD>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: text
      description: "Tipo de aplicación (dotnet-api | vuejs-frontend | lambda | eks-service) y ambiente destino"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Pipeline Azure DevOps generado"
      required: true
      type: text

acceptance-criteria:
  - "Sección 'Pipeline Azure DevOps generado' siempre presente con YAML Azure DevOps válido"
  - "Pipeline incluye stages: Build, Deploy_QA, Deploy_UAT y Deploy_PROD"
  - "Deploy_UAT y Deploy_PROD tienen approval gates configurados"
  - "Pipeline usa Variable Groups por ambiente y artefactos versionados"
  - "Deploy_PROD incluye task de rollback ante fallo y comentarios explicativos en cada sección clave"
---

Genera un pipeline Azure DevOps YAML completo para el tipo de aplicación indicado. Aplica buenas prácticas: variables por ambiente, stages separados, gates de aprobación en PROD, artefactos versionados.

Estructura del pipeline generado:

- **trigger** con branch filters
- **variables** con Variable Groups por ambiente
- **stages:**
  - `Build`: compilación, tests unitarios, publicación de artefacto
  - `Deploy_QA`: deploy automático a QA
  - `Deploy_UAT`: deploy con approval gate
  - `Deploy_PROD`: deploy con approval gate + rollback task
- **tasks** específicas según tipo (dotnet build, npm, aws cloudformation deploy, kubectl apply, etc.)

Incluye comentarios explicativos en cada sección clave.

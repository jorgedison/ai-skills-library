---
name: dev-deployment-validator
description: Verifica configuración de despliegue y detecta problemas antes de ejecutar el pipeline de deployment
version: "1.0"
skill-type: analysis
argument-hint: "<configuración de despliegue, pipeline YAML o descripción del ambiente>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.yaml, .yml, .json, .txt, .md]
      description: "Pipeline YAML de Azure DevOps o configuración del ambiente de despliegue"
    - type: text
      description: "Descripción del ambiente y configuración de despliegue"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Revisión de configuración"
      required: true
      type: table
      columns: [Item, Estado, Observación]
    - heading: "2. Problemas detectados"
      required: true
      type: table
      columns: [Severidad, Problema, Impacto, Corrección]
    - heading: "3. Variables y secretos"
      required: true
      type: list
    - heading: "4. Validaciones pre-despliegue"
      required: true
      type: list
    - heading: "5. Checklist de go/no-go"
      required: true
      type: table
      columns: [Item, "✅/❌", Notas]

acceptance-criteria:
  - "Secciones 1, 2, 3, 4 y 5 siempre presentes"
  - "Severidad en sección 2 usa escala 🔴 Bloqueador | 🟠 Crítico | 🟡 Advertencia"
  - "Sección '5. Checklist de go/no-go' incluye veredicto final explícito"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en despliegues .NET en AWS con Azure DevOps.

Valida la configuración de despliegue en $ARGUMENTS.

## 1. Revisión de configuración
| Item | Estado | Observación |
|------|--------|------------|
Items: Variables de entorno · Connection strings · Secretos · Configuración de AWS · Pipeline YAML

## 2. Problemas detectados
| Severidad | Problema | Impacto | Corrección |
|-----------|---------|---------|-----------|
🔴 Bloqueador | 🟠 Crítico | 🟡 Advertencia

## 3. Variables y secretos
- Variables de entorno requeridas vs configuradas
- Secretos en AWS Secrets Manager o Parameter Store
- Variables que podrían estar hardcodeadas (riesgo)

## 4. Validaciones pre-despliegue
- Health checks configurados correctamente
- Rollback plan verificado

## 5. Checklist de go/no-go
| Item | ✅/❌ | Notas |
|------|------|-------|

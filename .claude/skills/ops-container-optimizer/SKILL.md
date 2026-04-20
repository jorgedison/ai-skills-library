---
name: ops-container-optimizer
description: Analiza Dockerfiles y manifiestos Kubernetes y propone optimizaciones de tamaño, seguridad y rendimiento
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al Dockerfile o manifiesto K8s>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.dockerfile, .yaml, .yml, .txt]
      description: "Dockerfile o manifiesto Kubernetes"
    - type: text
      description: "Contenido del Dockerfile o manifiesto inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Para Dockerfiles evalúa"
      required: false
      type: text
    - heading: "Para manifiestos Kubernetes evalúa"
      required: false
      type: text

acceptance-criteria:
  - "Output incluye hallazgos clasificados por severidad: ALTA / MEDIA / BAJA"
  - "Output incluye versión optimizada del archivo analizado"
  - "Para Dockerfiles: evalúa imagen base, multi-stage build, capas, usuario non-root, secretos y .dockerignore"
  - "Para manifiestos K8s: evalúa resource requests/limits, probes, security context, ImagePullPolicy, réplicas mínimas y PodDisruptionBudget"
  - "Output escrito en español"
---

Analiza la configuración de contenedor proporcionada y entrega recomendaciones concretas.

**Para Dockerfiles evalúa:**
- Imagen base: ¿usa slim/alpine apropiado?
- Multi-stage build: ¿optimiza el artefacto final?
- Capas: ¿consolida RUN commands?
- Usuario: ¿corre como non-root?
- Secretos: ¿hardcodea credenciales?
- .dockerignore: ¿excluye archivos innecesarios?

**Para manifiestos Kubernetes evalúa:**
- Resource requests y limits definidos
- Liveness y readiness probes configurados
- Security context (runAsNonRoot, readOnlyRootFilesystem)
- ImagePullPolicy: Always en producción
- Replicas mínimas para alta disponibilidad
- PodDisruptionBudget configurado

Entrega: problemas detectados por severidad (ALTA/MEDIA/BAJA) + versión optimizada del archivo.

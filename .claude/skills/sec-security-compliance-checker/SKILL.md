---
name: sec-security-compliance-checker
description: Evalúa cumplimiento de controles de seguridad establecidos y genera evidencias documentadas para auditoría
version: "1.0"
skill-type: analysis
argument-hint: "<nombre del control o estándar: OWASP | ISO27001 | PCI-DSS | interno>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: text
      description: "Estándar o control a evaluar (OWASP | ISO27001 | PCI-DSS | interno)"
    - type: file
      formats: [.cs, .yaml, .json, .md, .txt]
      description: "Código, configuración o documentación a evaluar contra el estándar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Tabla de controles evaluados"
      required: true
      type: table
      columns: [Control, Estado, Evidencia, Gap]
    - heading: "Reporte de evidencias para auditoría"
      required: true
      type: text

acceptance-criteria:
  - "Tabla de controles evaluados siempre presente"
  - "Estado de cada control es uno de: CUMPLE | CUMPLE PARCIALMENTE | NO CUMPLE | NO APLICA"
  - "Controles con estado NO CUMPLE o CUMPLE PARCIALMENTE incluyen descripción del gap"
  - "Output escrito en español"
---

Evalúa el cumplimiento de los controles de seguridad de la organización para esta implementación.

**Framework de evaluación:**

Para cada control aplicable:
- Estado: CUMPLE / CUMPLE PARCIALMENTE / NO CUMPLE / NO APLICA
- Evidencia: artefacto que lo demuestra (código, config, reporte)
- Gap (si no cumple): qué falta implementar

**Controles comunes a evaluar:**
- Autenticación multifactor para accesos privilegiados
- Cifrado de datos sensibles en reposo y tránsito
- Logging de accesos y operaciones críticas
- Control de acceso basado en roles (mínimo privilegio)
- Gestión de secretos (sin hardcoding)
- Análisis de vulnerabilidades antes del deploy
- Backup y recuperación documentados

Genera: tabla de controles evaluados + reporte de evidencias para auditoría.

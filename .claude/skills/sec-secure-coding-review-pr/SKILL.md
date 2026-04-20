---
name: sec-secure-coding-review-pr
description: Revisión formal de seguridad de un Pull Request completo evaluando el diff de cambios con contexto de la funcionalidad
version: "1.0"
skill-type: analysis
argument-hint: "<diff del PR o descripción de cambios>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.diff, .cs, .ts, .vue, .md]
      description: "Diff del PR o archivos modificados"
    - type: text
      description: "Descripción de los cambios del PR pegada directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Integridad del cambio"
      required: true
      type: list
    - heading: "Pipeline de seguridad"
      required: true
      type: list
    - heading: "Documentación"
      required: false
      type: list
    - heading: "Veredicto final"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 'Integridad del cambio', 'Pipeline de seguridad' y 'Veredicto final' siempre presentes"
  - "Veredicto final es uno de: APROBADO | APROBADO CON CONDICIONES | RECHAZADO"
  - "Si veredicto es RECHAZADO o CON CONDICIONES, lista las condiciones bloqueantes explícitamente"
  - "Output escrito en español"
---

Realiza una revisión de seguridad formal de un Pull Request. A diferencia de la revisión durante desarrollo, aquí se evalúa el conjunto completo de cambios en contexto de la funcionalidad entregada.

Además del análisis de código (ver Skill secure-coding-reviewer), evalúa:

**Integridad del cambio:**
- ¿Los controles de seguridad requeridos en el análisis pre-sprint fueron implementados?
- ¿Los cambios introducen superficie de ataque nueva no documentada?
- ¿Se incluyeron tests de seguridad relevantes?

**Pipeline de seguridad:**
- ¿SonarCloud quality gate pasó?
- ¿Snyk sin vulnerabilidades CRÍTICAS/ALTAS sin resolver?
- ¿Secretos detectados en el diff?

**Documentación:**
- ¿Cambios en APIs documentados en OpenAPI/Swagger?
- ¿Cambios en permisos o roles documentados?

Veredicto final: APROBADO / APROBADO CON CONDICIONES / RECHAZADO

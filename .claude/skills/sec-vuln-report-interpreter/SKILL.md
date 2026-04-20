---
name: sec-vuln-report-interpreter
description: Interpreta y prioriza reportes de SonarCloud y Snyk determinando qué vulnerabilidades bloquean el despliegue
version: "1.0"
skill-type: analysis
argument-hint: "<reporte de SonarCloud | reporte de Snyk>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.json, .txt, .xml, .md]
      description: "Reporte exportado de SonarCloud o Snyk"
    - type: text
      description: "Contenido del reporte pegado directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Para reportes SonarCloud"
      required: false
      type: text
    - heading: "Para reportes Snyk"
      required: false
      type: text
    - heading: "Decisión de despliegue"
      required: true
      type: table
      columns: [Tipo, Severidad, "¿Bloquea deploy PROD?", Acción]

acceptance-criteria:
  - "Tabla 'Decisión de despliegue' siempre presente"
  - "Cada vulnerabilidad Critical o High indica explícitamente si bloquea el deploy a PROD"
  - "Incluye veredicto final: PUEDE DESPLEGAR | NO PUEDE DESPLEGAR"
  - "Output escrito en español"
---

Analiza el reporte de vulnerabilidades proporcionado y genera una priorización accionable.

**Para reportes SonarCloud:**
- Bugs, Vulnerabilities, Security Hotspots clasificados por severidad
- Quality Gate status: PASSED / FAILED y por qué
- Code Smells relevantes para seguridad
- Coverage de security tests

**Para reportes Snyk:**
- Vulnerabilidades en dependencias directas vs transitivas
- CVSS score y exploit available
- Fix disponible (versión que resuelve el CVE)
- Snyk ignore rules existentes: ¿justificadas?

**Decisión de despliegue:**
| Tipo | Severidad | ¿Bloquea deploy PROD? | Acción |
|---|---|---|---|
| Vulnerability | Critical | SI | Fix antes de merge |
| Vulnerability | High | Generalmente SI | Evaluar caso a caso |
| Vulnerability | Medium/Low | NO | Backlog de seguridad |

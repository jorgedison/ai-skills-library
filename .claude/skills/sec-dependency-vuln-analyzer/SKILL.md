---
name: sec-dependency-vuln-analyzer
description: Analiza dependencias NuGet y npm detectando CVEs, versiones desactualizadas y riesgos de supply chain
version: "1.0"
skill-type: analysis
argument-hint: "<ruta a .csproj, packages.lock.json o package.json>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.csproj, .json, .lock]
      description: "Archivo de dependencias: .csproj, packages.lock.json o package.json/package-lock.json"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Para NuGet (.NET)"
      required: false
      type: text
    - heading: "Para npm (Vue.js)"
      required: false
      type: text
    - heading: "Complementa con Snyk"
      required: false
      type: list
    - heading: "Tabla de dependencias vulnerables"
      required: true
      type: table
      columns: [Paquete, Versión actual, CVE, CVSS Score, Versión segura, Comando de actualización]

acceptance-criteria:
  - "Tabla de dependencias vulnerables siempre presente (vacía si no hay vulnerabilidades)"
  - "Cada CVE incluye CVSS score y comando de actualización"
  - "Output escrito en español"
---

Analiza las dependencias del proyecto y detecta vulnerabilidades y riesgos.

**Para NuGet (.NET):**
- Lee el archivo `.csproj` o `packages.lock.json`
- Identifica versiones con CVEs conocidos
- Detecta dependencias transitivas problemáticas
- Evalúa si se usa el último parche de seguridad

**Para npm (Vue.js):**
- Lee `package.json` y `package-lock.json`
- Identifica paquetes con vulnerabilidades críticas/altas
- Detecta dependencias deprecadas o sin mantenimiento
- Evalúa riesgo de typosquatting en nombres de paquetes

**Complementa con Snyk:**
- Cómo interpretar el reporte de Snyk integrado en el pipeline Azure DevOps
- Qué CVEs priorizar para parche inmediato vs aceptar riesgo

Genera: tabla de dependencias vulnerables con CVSS score + comandos de actualización.

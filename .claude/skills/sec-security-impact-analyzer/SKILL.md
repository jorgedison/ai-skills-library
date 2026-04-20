---
name: sec-security-impact-analyzer
description: Analiza un PBI e identifica riesgos de seguridad, clasificación de datos y controles requeridos antes del sprint
version: "1.0"
skill-type: analysis
argument-hint: "<PBI title> | <PBI description>"
allowed-tools: [Read, Bash, Grep]

input:
  accepts:
    - type: text
      description: "Título y descripción del PBI"
    - type: file
      formats: [.md, .txt, .docx]
      description: "Documento del PBI"
    - type: identifier
      description: "Número de PBI (ej. PBI-142)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del PBI"
      required: true
      type: text
    - heading: "2. Clasificación de Datos Involucrados"
      required: true
      type: table
      columns: [Tipo de dato, Clasificación, Regulación aplicable]
    - heading: "3. Riesgos de Seguridad Detectados"
      required: true
      type: table
      columns: [Riesgo, Categoría OWASP, Probabilidad, Impacto, Prioridad]
    - heading: "4. Controles de Seguridad Requeridos"
      required: true
      type: list
    - heading: "5. Nivel de Riesgo General"
      required: true
      type: text
    - heading: "6. Tareas de Seguridad Sugeridas para el Sprint"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 al 6 siempre presentes"
  - "Sección '5. Nivel de Riesgo General' clasifica como ALTO | MEDIO | BAJO con justificación"
  - "Sección '3' referencia categorías OWASP Top 10 2021"
  - "Output escrito en español con secciones numeradas"
---

Lee el PBI proporcionado y realiza un análisis de impacto de seguridad completo. Considera el stack: .NET 8 ASP.NET Core, Vue.js 3, AWS (Lambda, RDS SQL Server, DynamoDB, EKS), Azure DevOps.

Entrega el análisis en este formato:

**1. Resumen del PBI**
- Funcionalidad solicitada e impacto en superficie de ataque

**2. Clasificación de Datos Involucrados**
| Tipo de dato | Clasificación | Regulación aplicable |
|---|---|---|
| ... | Público / Interno / Confidencial / Restringido | GDPR / PCI-DSS / ninguna |

**3. Riesgos de Seguridad Detectados**
| Riesgo | Categoría OWASP | Probabilidad | Impacto | Prioridad |
|---|---|---|---|---|

**4. Controles de Seguridad Requeridos**
- Autenticación / Autorización necesaria
- Validación de entrada requerida
- Cifrado en tránsito y en reposo
- Logging y auditoría

**5. Nivel de Riesgo General**
- ALTO / MEDIO / BAJO con justificación
- ¿Requiere revisión de seguridad especializada? SI / NO

**6. Tareas de Seguridad Sugeridas para el Sprint**
- Lista de items a agregar al PBI o crear como tareas hijas en Azure DevOps

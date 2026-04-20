---
name: sec-security-incident-rca
description: Analiza incidentes de seguridad generando análisis forense, causa raíz y plan de remediación y contención
version: "1.0"
skill-type: analysis
argument-hint: "<descripción del incidente> [logs y evidencia disponible]"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del incidente de seguridad"
    - type: file
      formats: [.log, .txt, .md, .json]
      description: "Logs, evidencia o reporte del incidente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Clasificación del Incidente"
      required: true
      type: text
    - heading: "2. Línea de Tiempo del Incidente"
      required: true
      type: table
      columns: [Timestamp, Evento, Fuente, Acción tomada]
    - heading: "3. Alcance del Compromiso"
      required: true
      type: text
    - heading: "4. Causa Raíz"
      required: true
      type: text
    - heading: "5. Análisis Forense"
      required: false
      type: text
    - heading: "6. Plan de Remediación y Contención"
      required: true
      type: list
    - heading: "7. Lecciones Aprendidas y Mejoras de Detección"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3, 4 y 6 siempre presentes"
  - "Sección '1. Clasificación del Incidente' especifica Tipo (Data Breach | Unauthorized Access | Malware | DoS | Misconfiguration | Insider Threat) y Severidad (CRÍTICO | ALTO | MEDIO | BAJO)"
  - "Sección '4. Causa Raíz' incluye CVE o CWE cuando aplica"
  - "Output escrito en español con secciones numeradas"
---

Analiza el incidente de seguridad y genera el informe de respuesta a incidentes (IRI).

**Estructura del Informe:**

**1. Clasificación del Incidente**
- Tipo: Data Breach / Unauthorized Access / Malware / DoS / Misconfiguration / Insider Threat
- Severidad: CRÍTICO / ALTO / MEDIO / BAJO
- Estado: Contenido / En curso / Resuelto

**2. Línea de Tiempo del Incidente**
| Timestamp | Evento | Fuente | Acción tomada |

**3. Alcance del Compromiso**
- Sistemas afectados
- Datos potencialmente expuestos
- Usuarios impactados
- Ventana de compromiso (tiempo entre intrusión y detección)

**4. Causa Raíz**
- Vulnerabilidad explotada (CVE, CWE)
- Control de seguridad que falló o no existía

**5. Análisis Forense**
- Artefactos encontrados (IPs, hashes, payloads)
- Cadena de ataque (kill chain)

**6. Plan de Remediación y Contención**

**7. Lecciones Aprendidas y Mejoras de Detección**

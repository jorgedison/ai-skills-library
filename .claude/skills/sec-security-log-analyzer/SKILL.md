---
name: sec-security-log-analyzer
description: Analiza logs de seguridad de Wazuh, CloudTrail y aplicaciones detectando eventos sospechosos e IoC
version: "1.0"
skill-type: analysis
argument-hint: "<logs a analizar> [período de tiempo]"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.log, .txt, .json]
      description: "Logs de Wazuh, CloudTrail o aplicación"
    - type: text
      description: "Extracto de logs pegado directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Patrones a detectar"
      required: true
      type: list
    - heading: "Eventos clasificados"
      required: true
      type: table
      columns: [Timestamp, Evento, Fuente, Clasificación, Descripción]

acceptance-criteria:
  - "Tabla 'Eventos clasificados' siempre presente"
  - "Clasificación de cada evento es uno de: INCIDENTE | SOSPECHOSO | ANOMALÍA | INFORMATIVO"
  - "Eventos INCIDENTE o SOSPECHOSO incluyen acción recomendada"
  - "Output escrito en español"
---

Analiza los logs de seguridad proporcionados buscando indicadores de compromiso (IoC) y actividad sospechosa.

**Patrones a detectar:**

**Autenticación:**
- Múltiples intentos de login fallidos (brute force)
- Login exitoso después de múltiples fallos
- Login desde IP/país inusual
- Uso de credenciales fuera de horario laboral

**Autorización:**
- Accesos a recursos no permitidos (403 repetidos)
- Escalamiento de privilegios
- Acceso masivo a registros (posible data exfiltration)

**Aplicación:**
- Patrones de SQL injection en logs de queries
- XSS payloads en parámetros de request
- Path traversal attempts
- Errores 500 masivos (posible fuzzing)

**Infraestructura (CloudTrail):**
- Cambios en IAM roles o políticas
- Security group modifications
- Accesos a secrets desde IPs no esperadas
- Llamadas API desde regiones no habituales

Clasifica: INCIDENTE / SOSPECHOSO / ANOMALÍA / INFORMATIVO

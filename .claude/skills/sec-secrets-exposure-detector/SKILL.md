---
name: sec-secrets-exposure-detector
description: Detecta credenciales, API keys, tokens y secretos expuestos en código, configs y archivos de configuración
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al archivo o directorio a escanear>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .json, .yaml, .yml, .env, .txt, .md, .config, .xml]
      description: "Archivo de código, configuración o directorio a escanear"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Credenciales hardcodeadas"
      required: false
      type: list
    - heading: "Tokens y certificados"
      required: false
      type: list
    - heading: "Configuraciones inseguras"
      required: false
      type: list
    - heading: "Resumen de hallazgos"
      required: true
      type: table
      columns: [Archivo, Línea, Tipo de secreto, Severidad, Acción requerida]

acceptance-criteria:
  - "Tabla 'Resumen de hallazgos' siempre presente (vacía si no hay hallazgos)"
  - "Cada hallazgo incluye archivo, línea y acción requerida"
  - "Severidad clasificada como Crítica | Alta | Media | Baja"
  - "Output escrito en español"
---

Escanea el código y configuraciones buscando secretos expuestos. Busca patrones de:

**Credenciales hardcodeadas:**
- Connection strings con usuario/contraseña en texto plano
- API keys en formato `key=`, `apikey=`, `api_key=`, `token=`
- AWS Access Keys (`AKIA[0-9A-Z]{16}`)
- Passwords en variables con nombres como `password`, `pwd`, `passwd`, `secret`

**Tokens y certificados:**
- JWT tokens hardcodeados (eyJ...)
- Private keys (`-----BEGIN RSA PRIVATE KEY-----`)
- Tokens de Azure DevOps, SonarCloud, Snyk

**Configuraciones inseguras:**
- `appsettings.json` con secretos (no reemplazados por referencias a Secrets Manager)
- `.env` files committeados
- `launchSettings.json` con credenciales de desarrollo

Para cada hallazgo: archivo, línea, tipo de secreto, severidad, acción requerida.

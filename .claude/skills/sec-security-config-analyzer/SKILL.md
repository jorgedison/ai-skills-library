---
name: sec-security-config-analyzer
description: Analiza configuración de seguridad de apps .NET y servicios AWS antes del despliegue detectando hardening insuficiente
version: "1.0"
skill-type: analysis
argument-hint: "<ruta a appsettings.json, template CloudFormation o configuración de servicio>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.json, .yaml, .yml, .xml, .config]
      description: "appsettings.json, template CloudFormation o configuración de servicio AWS"
    - type: text
      description: "Configuración pegada directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Para aplicaciones .NET"
      required: false
      type: list
    - heading: "Para AWS (CloudFormation / servicios)"
      required: false
      type: list
    - heading: "Para API Gateway"
      required: false
      type: list
    - heading: "Hallazgos de configuración"
      required: true
      type: table
      columns: [Ítem, Estado, Severidad, Corrección recomendada]

acceptance-criteria:
  - "Tabla 'Hallazgos de configuración' siempre presente"
  - "Severidad clasificada como Crítica | Alta | Media | Baja"
  - "Cada hallazgo incluye corrección concreta (parámetro, valor o acción)"
  - "Output escrito en español"
---

Analiza la configuración de seguridad de la aplicación e infraestructura antes del despliegue.

**Para aplicaciones .NET:**
- HTTPS forzado (`UseHttpsRedirection`, `RequireHttpsMetadata`)
- Headers de seguridad: HSTS, CSP, X-Frame-Options, X-Content-Type-Options
- CORS configurado restrictivamente (no `AllowAnyOrigin` en producción)
- Cookie settings: HttpOnly, Secure, SameSite
- Error handling: sin stack traces en producción
- Rate limiting configurado

**Para AWS (CloudFormation / servicios):**
- Security groups sin reglas excesivamente permisivas
- IAM roles con least privilege
- S3 sin acceso público
- RDS con encryption en reposo y en tránsito
- CloudTrail y CloudWatch Logs habilitados
- VPC endpoints para servicios internos

**Para API Gateway:**
- Throttling configurado
- WAF habilitado (si aplica producción)
- API key o autorización requerida

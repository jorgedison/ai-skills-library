---
name: sec-secure-coding-reviewer
description: Revisa código .NET/Vue.js buscando vulnerabilidades OWASP, inyecciones, manejo inseguro de datos y exposición de información
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al archivo o fragmento de código a revisar>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .diff, .md]
      description: "Código fuente .NET o Vue.js a revisar"
    - type: text
      description: "Fragmento de código pegado directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Checklist de revisión por categoría"
      required: true
      type: list
    - heading: "Vulnerabilidades detectadas"
      required: true
      type: table
      columns: [CWE, Categoría OWASP, Severidad, Descripción, Línea, Corrección]

acceptance-criteria:
  - "Tabla 'Vulnerabilidades detectadas' siempre presente (vacía si no hay vulnerabilidades)"
  - "Cada vulnerabilidad incluye CWE ID y categoría OWASP Top 10 2021"
  - "Severidad clasificada como Crítica | Alta | Media | Baja"
  - "Incluye código corregido para vulnerabilidades Críticas y Altas"
  - "Output escrito en español"
---

Analiza el código proporcionado y detecta vulnerabilidades de seguridad. Aplica las categorías OWASP Top 10 como marco de referencia.

**Checklist de revisión por categoría:**

**Inyecciones (A03):**
- SQL Injection: ¿parámetros sin sanitizar en queries? ¿ORM usado correctamente?
- XSS: ¿output sin encode en Vue.js? ¿v-html con datos no confiables?
- Command Injection: ¿Process.Start con input de usuario?

**Autenticación rota (A07):**
- ¿Contraseñas en texto plano o con hash débil (MD5, SHA1)?
- ¿JWT validado correctamente (firma, expiración, issuer)?
- ¿Brute force protection implementado?

**Exposición de datos (A02):**
- ¿Datos sensibles en logs?
- ¿PII en URLs o query strings?
- ¿Respuestas API devuelven más datos de los necesarios?

**Control de acceso (A01):**
- ¿Verificación de autorización en cada endpoint?
- ¿IDOR posible (acceso a recursos de otros usuarios por ID)?

**Configuración incorrecta (A05):**
- ¿Mensajes de error exponen stack trace?
- ¿Headers de seguridad configurados?

Para cada vulnerabilidad: CWE/CVE de referencia + severidad + código corregido.

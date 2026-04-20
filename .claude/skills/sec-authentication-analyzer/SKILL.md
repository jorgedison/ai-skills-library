---
name: sec-authentication-analyzer
description: Analiza implementación de autenticación JWT/OAuth/OIDC en .NET y Vue.js detectando vulnerabilidades y malas configuraciones
version: "1.0"
skill-type: analysis
argument-hint: "<ruta a código de autenticación o configuración de auth>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .json, .yaml, .yml, .md, .txt]
      description: "Código de autenticación .NET, configuración JWT/OAuth o startup de la aplicación"
    - type: text
      description: "Fragmento de código o configuración de autenticación pegado directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Evaluación de JWT"
      required: true
      type: list
    - heading: "Evaluación de OAuth 2.0 / OIDC"
      required: false
      type: list
    - heading: "Evaluación de configuración .NET"
      required: true
      type: list

acceptance-criteria:
  - "Sección 'Evaluación de JWT' siempre presente con análisis de algoritmo, validación de claims y almacenamiento en frontend"
  - "Cada vulnerabilidad incluye severidad (Crítica/Alta/Media/Baja) y corrección recomendada"
  - "Output escrito en español"
---

Analiza la implementación de autenticación y entrega una evaluación de seguridad.

**Evaluación de JWT:**
- Algoritmo de firma: ¿RS256 o HS256? ¿"none" aceptado?
- Validación: issuer, audience, expiración, not-before
- Claims: ¿datos sensibles en payload? ¿roles en el token?
- Renovación: ¿refresh token implementado correctamente?
- Almacenamiento en frontend: ¿localStorage (inseguro) vs httpOnly cookie?

**Evaluación de OAuth 2.0 / OIDC:**
- ¿PKCE implementado en SPA Vue.js?
- ¿State parameter para prevenir CSRF?
- ¿Redirect URIs restringidos y validados?
- ¿Client secret expuesto en frontend?

**Evaluación de configuración .NET:**
- AddAuthentication / AddJwtBearer configurado correctamente
- ValidateIssuer / ValidateAudience / ValidateLifetime habilitados
- RequireHttpsMetadata en producción

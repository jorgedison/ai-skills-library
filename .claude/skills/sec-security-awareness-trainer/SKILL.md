---
name: sec-security-awareness-trainer
description: Genera material de capacitación y concientización en seguridad personalizado por rol y stack tecnológico
version: "1.0"
skill-type: generation
argument-hint: "<rol destinatario: developers | devops | qa | todos> <tema: owasp | secretos | phishing | cloud>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: text
      description: "Rol destinatario (developers | devops | qa | todos) y tema (owasp | secretos | phishing | cloud)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Formatos de material disponibles"
      required: true
      type: list
    - heading: "Temas por rol"
      required: true
      type: text
    - heading: "Material generado"
      required: true
      type: text

acceptance-criteria:
  - "Material adaptado al rol especificado en el input"
  - "Incluye al menos uno de: guía de buenas prácticas, quiz, caso de estudio, checklist o cheat sheet"
  - "Ejemplos en C# o TypeScript/Vue cuando el rol es developers"
  - "Output escrito en español"
---

Genera material de capacitación en seguridad adaptado al rol y al stack tecnológico de la empresa.

**Formatos de material disponibles:**
- Guía de buenas prácticas de seguridad (por rol)
- Quiz de verificación de conocimiento
- Caso de estudio basado en vulnerabilidades reales del stack
- Checklist personal de seguridad
- Cheat sheet de referencias rápidas

**Temas por rol:**

*Desarrolladores .NET/Vue.js:* OWASP Top 10 con ejemplos en C#/TypeScript, manejo seguro de secrets, validación de inputs, JWT seguro

*DevOps:* IaC security, secretos en pipelines, security groups, IAM least privilege, hardening de contenedores

*QA:* casos de prueba de seguridad, cómo usar OWASP ZAP, reportar vulnerabilidades

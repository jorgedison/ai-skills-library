---
name: sec-security-docs-generator
description: Genera documentación de seguridad, reportes de evidencias y registros de auditoría para compliance y trazabilidad
version: "1.0"
skill-type: generation
argument-hint: "<tipo de documento: evidencia-auditoria | politica-seguridad | informe-pentest | reporte-cumplimiento>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: text
      description: "Tipo de documento a generar (evidencia-auditoria | politica-seguridad | informe-pentest | reporte-cumplimiento)"
    - type: file
      formats: [.md, .txt, .json, .yaml]
      description: "Hallazgos o datos a incluir en el documento"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Documento generado"
      required: true
      type: text

acceptance-criteria:
  - "Documento del tipo solicitado siempre presente y completo"
  - "Formato compatible con Confluence / Azure DevOps Wiki (markdown)"
  - "Incluye tabla de controles o hallazgos con responsables y fechas cuando aplique"
  - "Output escrito en español"
---

Genera el documento de seguridad solicitado en el formato adecuado para el propósito indicado.

**Tipos de documentos:**

1. **Reporte de Evidencias para Auditoría:** tabla de controles evaluados, artefactos de evidencia, responsables y fechas
2. **Política de Seguridad de Desarrollo:** estándares de codificación segura, requisitos de revisión, herramientas mandatorias
3. **Informe de Pruebas de Seguridad:** hallazgos, CVSS scores, evidencias, estado de remediación
4. **Registro de Riesgos Aceptados:** riesgos identificados, evaluación, aprobación formal, fecha de revisión
5. **Checklist de Verificación de Seguridad:** por release, por tipo de cambio

Aplica formato compatible con Confluence / Azure DevOps Wiki.

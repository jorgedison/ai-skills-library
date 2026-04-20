---
name: dba-data-sensitivity-detector
description: Detecta datos sensibles o regulados en PBIs o esquemas de base de datos
version: "1.0"
skill-type: analysis
argument-hint: "<PBI, script DDL, o esquema de tabla>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .sql, .md, .txt]
      description: "PBI, script DDL o esquema de tabla"
    - type: text
      description: "Descripción inline del PBI o esquema a analizar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo"
      required: true
      type: text
    - heading: "2. Clasificación de datos detectados"
      required: true
      type: table
      columns: ["Columna / Campo", "Tipo de dato sensible", "Regulación aplicable", "Nivel de riesgo", "Acción recomendada"]
    - heading: "3. Controles recomendados"
      required: true
      type: list
    - heading: "4. Preguntas de cumplimiento"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2 y 3 siempre presentes"
  - "Sección '1. Resumen' incluye: ¿Hay datos sensibles? (Sí/No/Probable), Nivel de riesgo general (ALTO/MEDIO/BAJO) y ¿Requiere revisión de seguridad?"
  - "Sección '2. Clasificación' evalúa: PII, datos financieros, datos de salud, credenciales y datos corporativos sensibles"
  - "Sección '3. Controles' aborda: cifrado en reposo, enmascaramiento en no-prod, auditoría de acceso, exclusión de logs y política de retención"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior con conocimiento en protección de datos y cumplimiento regulatorio.

Analiza el contenido en $ARGUMENTS para detectar datos sensibles.

## 1. Resumen ejecutivo
- ¿Hay datos sensibles o regulados? Sí / No / Probable
- Nivel de riesgo general: ALTO / MEDIO / BAJO
- ¿Requiere revisión del equipo de seguridad antes de implementar?

## 2. Clasificación de datos detectados
| Columna / Campo | Tipo de dato sensible | Regulación aplicable | Nivel de riesgo | Acción recomendada |
|-----------------|----------------------|---------------------|-----------------|-------------------|

Tipos de datos sensibles:
- PII (Personally Identifiable Information): nombre, email, teléfono, dirección, fecha de nacimiento, DNI/CURP/cédula
- Datos financieros: número de tarjeta, cuenta bancaria, CVV, saldo
- Datos de salud: diagnósticos, medicamentos, historial médico
- Credenciales: contraseñas, tokens, API keys
- Datos corporativos sensibles: salarios, contratos, información estratégica

## 3. Controles recomendados
Para cada tipo de dato sensible detectado:
- ¿Debe estar cifrado en reposo? (TDE, column-level encryption)
- ¿Debe enmascararse en ambientes no productivos? (Dynamic Data Masking)
- ¿Requiere auditoría de acceso?
- ¿Debe ser excluido de logs y mensajes de error?
- ¿Requiere política de retención y eliminación?

## 4. Preguntas de cumplimiento
Lista de preguntas a responder con el equipo legal/seguridad antes de implementar.

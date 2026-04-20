---
name: dev-sonar-resolver
description: Analiza reportes SonarCloud, prioriza issues críticos y altos y sugiere correcciones de código
version: "1.0"
skill-type: analysis
argument-hint: "<reporte de SonarCloud o lista de issues>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.json, .txt, .md, .xml]
      description: "Reporte exportado de SonarCloud o lista de issues"
    - type: text
      description: "Lista de issues pegada directamente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del reporte"
      required: true
      type: text
    - heading: "2. Issues bloqueadores del Quality Gate"
      required: false
      type: table
      columns: [Issue, Regla Sonar, Archivo, Línea, Corrección]
    - heading: "3. Issues críticos y altos priorizados"
      required: true
      type: table
      columns: [Prioridad, Issue, Tipo, Esfuerzo, Corrección sugerida]
    - heading: "4. Correcciones de código"
      required: false
      type: text
    - heading: "5. Issues a ignorar (False Positives)"
      required: false
      type: list
    - heading: "6. Plan de resolución"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 3 y 6 siempre presentes"
  - "Sección '1. Resumen del reporte' incluye Quality Gate: ✅ Pasa | ❌ Falla"
  - "Sección 3 clasifica tipos como Bug | Vulnerability | Code Smell | Security Hotspot"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en calidad de código y resolución de issues de SonarCloud.

Analiza el reporte de Sonar en $ARGUMENTS y genera el plan de resolución.

## 1. Resumen del reporte
- Total de issues por severidad
- Deuda técnica estimada
- Quality Gate: ✅ Pasa | ❌ Falla

## 2. Issues bloqueadores del Quality Gate
| Issue | Regla Sonar | Archivo | Línea | Corrección |
|-------|------------|---------|-------|-----------|

## 3. Issues críticos y altos priorizados
| Prioridad | Issue | Tipo | Esfuerzo | Corrección sugerida |
|-----------|-------|------|---------|---------------------|
Tipos: Bug · Vulnerability · Code Smell · Security Hotspot

## 4. Correcciones de código
Código corregido para cada issue crítico.

## 5. Issues a ignorar (False Positives)
- Issues que probablemente son falsos positivos con justificación
- Cómo marcarlos en SonarCloud

## 6. Plan de resolución
- Issues a resolver en este sprint
- Issues para siguiente sprint
- Tiempo estimado total

---
name: ba-backlog-prioritization-advisor
description: Sugiere priorización del backlog basada en valor de negocio, dependencias técnicas e impacto para optimizar el orden de desarrollo
version: "1.0"
skill-type: advisory
argument-hint: "<lista de PBIs con descripción o archivo de backlog>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx, .csv]
      description: "Archivo de backlog o lista de PBIs con descripción"
    - type: text
      description: "Lista de PBIs con descripción inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen de priorización"
      required: true
      type: text
    - heading: "2. Evaluación por PBI"
      required: true
      type: table
      columns: [PBI, Valor de negocio, Urgencia, Riesgo si no se hace, Esfuerzo estimado, Dependencias, Score final]
    - heading: "3. Priorización recomendada"
      required: true
      type: text
    - heading: "4. Mapa de dependencias"
      required: true
      type: text
    - heading: "5. Orden óptimo de desarrollo"
      required: true
      type: list
    - heading: "6. Riesgos de la priorización propuesta"
      required: false
      type: table
      columns: [Riesgo, PBIs afectados, Mitigación]
    - heading: "7. Recomendaciones al Product Owner"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 5 y 7 siempre presentes"
  - "Sección '2. Evaluación por PBI' incluye score calculado con fórmula (Valor × 2 + Urgencia + Riesgo) / Esfuerzo"
  - "Sección '3. Priorización recomendada' categoriza PBIs en: Prioridad 1 / Prioridad 2 / Prioridad 3 / En espera"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en gestión de producto y priorización de backlog.

Analiza y prioriza el backlog en $ARGUMENTS.

## 1. Resumen de priorización
- Total de PBIs analizados: X
- PBIs recomendados para próximo sprint: X
- PBIs bloqueados por dependencias: X
- PBIs con información insuficiente: X

## 2. Evaluación por PBI
| PBI | Valor de negocio (1-5) | Urgencia (1-5) | Riesgo si no se hace (A/M/B) | Esfuerzo estimado | Dependencias | Score final |
|-----|----------------------|----------------|------------------------------|-------------------|-------------|-------------|

**Fórmula Score:** (Valor × 2 + Urgencia + Riesgo) / Esfuerzo

## 3. Priorización recomendada

### 🔴 Prioridad 1 — Implementar en el próximo sprint
| PBI | Justificación |
|-----|--------------|

### 🟠 Prioridad 2 — Sprint siguiente
| PBI | Justificación |
|-----|--------------|

### 🟡 Prioridad 3 — Backlog refinado
| PBI | Justificación |
|-----|--------------|

### ⚪ En espera / Requiere más información
| PBI | Bloqueante |
|-----|-----------|

## 4. Mapa de dependencias
```
PBI-001 ──requiere──► PBI-003
PBI-002 ──requiere──► PBI-001
PBI-004 (independiente)
```

## 5. Orden óptimo de desarrollo
Considerando dependencias y valor de negocio:
1. PBI-XXX — Razón
2. PBI-YYY — Razón
3. ...

## 6. Riesgos de la priorización propuesta
| Riesgo | PBIs afectados | Mitigación |
|--------|---------------|-----------|

## 7. Recomendaciones al Product Owner
- PBIs que requieren clarificación antes de comprometerse al sprint
- Decisiones de negocio que deben tomarse esta semana

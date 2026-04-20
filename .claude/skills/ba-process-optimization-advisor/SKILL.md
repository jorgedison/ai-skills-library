---
name: ba-process-optimization-advisor
description: Analiza procesos documentados y detecta cuellos de botella, ineficiencias y propone el proceso TO-BE optimizado
version: "1.0"
skill-type: advisory
argument-hint: "<documentación del proceso AS-IS o descripción del proceso actual>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Documentación del proceso AS-IS"
    - type: text
      description: "Descripción inline del proceso actual"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo"
      required: true
      type: text
    - heading: "2. Diagnóstico del proceso AS-IS"
      required: true
      type: text
    - heading: "3. Proceso TO-BE propuesto"
      required: true
      type: text
    - heading: "4. Comparativa AS-IS vs TO-BE"
      required: true
      type: table
      columns: [Dimensión, AS-IS, TO-BE, "Mejora esperada"]
    - heading: "5. Cambios de reglas de negocio requeridos"
      required: false
      type: list
    - heading: "6. Requisitos para implementar el TO-BE"
      required: true
      type: list
    - heading: "7. Riesgos de la transformación"
      required: true
      type: table
      columns: [Riesgo, "Probabilidad (A/M/B)", "Impacto (A/M/B)", Mitigación]
    - heading: "8. Recomendación de prioridad"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 6, 7 y 8 siempre presentes"
  - "Sección '2. Diagnóstico' incluye subsección de cuellos de botella y subsección de ineficiencias detectadas"
  - "Sección '3. Proceso TO-BE' incluye flujo en texto: [Inicio] → [Actividad optimizada] → [Fin]"
  - "Sección '4. Comparativa' incluye filas: Pasos del proceso, Actores involucrados, Tiempo estimado, Puntos de aprobación"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en mejora y optimización de procesos.

Analiza el proceso descrito en $ARGUMENTS y genera el análisis de optimización.

## 1. Resumen ejecutivo
- Proceso analizado
- Principal oportunidad de mejora identificada
- Beneficio esperado

## 2. Diagnóstico del proceso AS-IS
### Cuellos de botella identificados
| # | Etapa del proceso | Problema | Causa raíz | Impacto (A/M/B) |
|---|-------------------|----------|------------|-----------------|

### Ineficiencias detectadas
| Tipo | Descripción | Tiempo/costo estimado perdido |
|------|-------------|-------------------------------|
| Reproceso | | |
| Espera | | |
| Tarea manual automatizable | | |
| Aprobación innecesaria | | |

## 3. Proceso TO-BE propuesto
Descripción del proceso optimizado paso a paso:
1. [Paso optimizado] — [Actor] — [Mejora respecto al AS-IS]

### Flujo TO-BE en texto
```
[Inicio] → [Actividad optimizada 1] → [Actividad optimizada 2] → [Fin]
```

## 4. Comparativa AS-IS vs TO-BE
| Dimensión | AS-IS | TO-BE | Mejora esperada |
|-----------|-------|-------|-----------------|
| Pasos del proceso | | | |
| Actores involucrados | | | |
| Tiempo estimado | | | |
| Puntos de aprobación | | | |

## 5. Cambios de reglas de negocio requeridos
- [Regla actual] → [Regla propuesta] — Justificación

## 6. Requisitos para implementar el TO-BE
- Cambios de sistema requeridos
- Cambios organizacionales requeridos
- Capacitación necesaria

## 7. Riesgos de la transformación
| Riesgo | Probabilidad (A/M/B) | Impacto (A/M/B) | Mitigación |
|--------|---------------------|-----------------|------------|

## 8. Recomendación de prioridad
- Implementar de inmediato | A corto plazo | A mediano plazo — Justificación

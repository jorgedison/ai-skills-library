---
name: qa-quality-metrics-reporter
description: Genera reportes formales de métricas de calidad con bugs, cobertura y tendencias por release
version: "1.0"
skill-type: generation
argument-hint: "<métricas del sprint/release: bugs encontrados, casos ejecutados, cobertura>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Métricas del sprint/release: bugs encontrados, casos ejecutados, cobertura"
    - type: file
      formats: [.md, .txt, .csv, .json]
      description: "Reporte de métricas del sprint o release"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo"
      required: true
      type: table
      columns: [KPI, Valor, Objetivo, Estado]
    - heading: "2. Análisis de defectos"
      required: true
      type: table
      columns: [Severidad, Encontrados, Corregidos, Cerrados, Pendientes]
    - heading: "3. Distribución de bugs por módulo"
      required: false
      type: table
      columns: [Módulo, "# Bugs", Severidad predominante, Tendencia]
    - heading: "4. Métricas de pruebas"
      required: true
      type: table
      columns: [Tipo de prueba, Planificados, Ejecutados, Pasaron, Fallaron]
    - heading: "5. Tendencias vs sprint anterior"
      required: false
      type: text
    - heading: "6. Lecciones aprendidas"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2 y 4 siempre presentes"
  - "Sección '1. Resumen ejecutivo' incluye KPIs: Bugs encontrados, Bugs críticos/altos, Cobertura y Bugs escapados"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en métricas y reporting de calidad.

Genera el reporte de métricas de calidad para el release en $ARGUMENTS.

## Reporte de Calidad

### 1. Resumen ejecutivo
| KPI | Valor | Objetivo | Estado |
|-----|-------|---------|--------|
| Bugs encontrados | | ≤ X | |
| Bugs críticos/altos | | 0 | |
| Cobertura de pruebas | | ≥ 80% | |
| Bugs escapados | | 0 | |

### 2. Análisis de defectos
| Severidad | Encontrados | Corregidos | Cerrados | Pendientes |
|-----------|------------|-----------|---------|-----------|

### 3. Distribución de bugs por módulo
| Módulo | # Bugs | Severidad predominante | Tendencia |
|--------|--------|----------------------|-----------|

### 4. Métricas de pruebas
| Tipo de prueba | Planificados | Ejecutados | Pasaron | Fallaron |
|---------------|-------------|-----------|--------|--------|

### 5. Tendencias vs sprint anterior
Comparativa de densidad de bugs, cobertura y escapados.

### 6. Lecciones aprendidas
- Áreas de mejora identificadas
- Acciones para el próximo sprint

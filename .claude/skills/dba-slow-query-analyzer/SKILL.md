---
name: dba-slow-query-analyzer
description: Analiza slow query log o DMVs de SQL Server e identifica queries problemáticas con plan de acción
version: "1.0"
skill-type: analysis
argument-hint: "<slow query log, output de DMVs, o archivo con queries lentas>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.log, .txt, .sql]
      description: "Slow query log, output de DMVs o archivo con queries lentas"
    - type: text
      description: "Queries lentas o output de DMVs inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo"
      required: true
      type: text
    - heading: "2. Top queries problemáticas"
      required: true
      type: table
      columns: ["#", "Query (resumida)", "Avg ms", "Ejecuciones/día", "Impacto total", "Tipo de problema", Prioridad]
    - heading: "3. Plan de acción detallado (top 5)"
      required: true
      type: text
    - heading: "4. Scripts de diagnóstico DMV"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1, 2 y 3 siempre presentes"
  - "Sección '1. Resumen' incluye: total de queries analizadas, cantidad con problema crítico y alto, tiempo CPU/IO recuperable con optimizaciones"
  - "Sección '2. Top queries' clasifica por tipo: MISSING_INDEX, STATS_OUTDATED, QUERY_REWRITE, PARAMETER_SNIFFING, BLOCKING, TABLE_SCAN"
  - "Sección '3. Plan de acción' cubre las 5 queries más críticas con: query identificada, problema raíz, solución y script listo"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior analizando el rendimiento de queries en SQL Server / RDS.

Analiza el contenido en $ARGUMENTS y produce el reporte de queries problemáticas.

## 1. Resumen ejecutivo
- Total de queries únicas analizadas
- Queries con problema crítico (acción inmediata): N
- Queries con problema alto (resolver este sprint): N
- Tiempo total de CPU/IO que se puede recuperar con optimizaciones

## 2. Top queries problemáticas
Ordenadas por impacto total (avg_time × execution_count):
| # | Query (resumida) | Avg ms | Ejecuciones/día | Impacto total | Tipo de problema | Prioridad |
|---|-----------------|--------|-----------------|---------------|-----------------|-----------|

Tipos de problema:
- MISSING_INDEX: le falta un índice
- STATS_OUTDATED: estadísticas desactualizadas (rows estimadas vs reales muy diferentes)
- QUERY_REWRITE: puede reescribirse más eficientemente
- PARAMETER_SNIFFING: el plan varía según el parámetro de entrada
- BLOCKING: está siendo bloqueada por otra query
- TABLE_SCAN: hace scan completo de tabla grande

## 3. Plan de acción detallado (top 5)
Para cada una de las 5 queries más críticas:
- Query identificada
- Problema raíz
- Solución recomendada
- Script listo (índice, UPDATE STATISTICS, reescritura, hint)
- Impacto esperado de la solución

## 4. Scripts de diagnóstico DMV
Para investigación adicional:

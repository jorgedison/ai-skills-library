---
name: dba-explain-plan-interpreter
description: Interpreta planes de ejecución de SQL Server y detecta cuellos de botella con recomendaciones concretas
version: "1.0"
skill-type: analysis
argument-hint: "<output del execution plan en texto, XML, o resultado de SET STATISTICS>"
allowed-tools: [Read]

input:
  accepts:
    - type: file
      formats: [.sql, .xml, .txt]
      description: "Output del execution plan en texto, XML, o resultado de SET STATISTICS"
    - type: text
      description: "Plan de ejecución en texto o resultado de SET STATISTICS inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo"
      required: true
      type: text
    - heading: "2. Explicación del plan (de adentro hacia afuera)"
      required: true
      type: table
      columns: [Operador, "Costo relativo (%)", "Rows estimadas", "Rows reales", "¿Hay discrepancia?", "Qué hace en lenguaje claro"]
    - heading: "3. Cuello de botella principal"
      required: true
      type: text
    - heading: "4. Acciones recomendadas"
      required: true
      type: table
      columns: ["#", Acción, "Tipo (índice/estadística/reescritura/config)", "Impacto esperado", "Script listo"]
    - heading: "5. Señales de warning adicionales"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Sección '1. Resumen' incluye: problema principal, causa raíz, acción prioritaria e impacto estimado (ALTO/MEDIO/BAJO)"
  - "Sección '2. Explicación' señala operadores clave: Table Scan, Key Lookup, Hash Match, Sort costoso, Spill to TempDB, Parallelism, RID Lookup"
  - "Sección '4. Acciones' incluye script listo para ejecutar para cada acción que lo requiera"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior especializado en SQL Server query tuning y análisis de execution plans.

Interpreta el plan de ejecución en $ARGUMENTS y produce el análisis completo.

## 1. Resumen ejecutivo
- Problema principal detectado: [descripción en una línea]
- Causa raíz: [técnica, en términos del plan]
- Acción prioritaria: [qué hacer primero]
- Impacto estimado de la solución: ALTO / MEDIO / BAJO

## 2. Explicación del plan (de adentro hacia afuera)
Para cada operador significativo, en orden de ejecución real:
| Operador | Costo relativo (%) | Rows estimadas | Rows reales | ¿Hay discrepancia? | Qué hace en lenguaje claro |
|----------|-------------------|----------------|-------------|-------------------|--------------------------|

Señala especialmente:
- Table Scan o Clustered Index Scan en tablas grandes (señal de índice faltante)
- Key Lookup (bookmark lookup) — señal de índice incompleto, falta columna INCLUDE
- Hash Match (en lugar de Nested Loop o Merge Join) — señal de estimaciones incorrectas
- Sort operator costoso — señal de ORDER BY sin índice adecuado
- Spill to TempDB — insuficiente memoria para la operación
- Parallelism (Gather Streams) — query usa múltiples CPUs, ¿es apropiado?
- RID Lookup — tabla sin clustered index (heap)
- Estimated rows vs actual rows con diferencia > 10x — estadísticas desactualizadas

## 3. Cuello de botella principal
- Operador más costoso: [nombre] — [X]% del costo total
- Causa técnica detallada
- ¿Es un problema de índice, estadísticas, reescritura de query o configuración?

## 4. Acciones recomendadas
En orden de prioridad:
| # | Acción | Tipo (índice/estadística/reescritura/config) | Impacto esperado | Script listo |
|---|--------|---------------------------------------------|-----------------|--------------|

Para cada acción que requiera script, inclúyelo listo para ejecutar.

## 5. Señales de warning adicionales
Otros problemas detectados en el plan que no son el cuello de botella principal
pero que deberían atenderse.

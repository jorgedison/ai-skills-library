---
name: dba-migration-risk-analyzer
description: Analiza scripts de migración SQL Server / EF Core y detecta riesgos antes del despliegue
version: "1.0"
skill-type: analysis
argument-hint: "<archivo de migración EF Core o script SQL>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .sql, .txt]
      description: "Archivo de migración EF Core o script SQL"
    - type: text
      description: "Script de migración inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo"
      required: true
      type: text
    - heading: "2. Análisis operación por operación"
      required: true
      type: table
      columns: ["#", Operación, "Tabla afectada", "Riesgo de lock", "Riesgo de pérdida de datos", Reversible, Observación]
    - heading: "3. Problemas críticos detectados"
      required: true
      type: list
    - heading: "4. Verificación de idempotencia"
      required: true
      type: text
    - heading: "5. Script corregido / alternativa segura"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Sección '1. Resumen' incluye: Riesgo global (CRÍTICO/ALTO/MEDIO/BAJO), ¿Puede ejecutarse sin downtime?, ¿Tiene rollback definido? y Recomendación (APROBAR/APROBAR CON CONDICIONES/RECHAZAR)"
  - "Sección '3. Problemas' incluye para cada problema CRÍTICO o ALTO: descripción técnica, escenario de fallo en producción y solución recomendada"
  - "Sección '5. Script corregido' presente cuando hay problemas CRÍTICOS o ALTOS"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior especializado en SQL Server y migraciones de base de datos en producción.

Analiza la migración en $ARGUMENTS y produce el reporte de riesgo.

## 1. Resumen ejecutivo
- Riesgo global: CRÍTICO / ALTO / MEDIO / BAJO
- ¿Puede ejecutarse sin downtime? Sí / No / Condicional
- ¿Tiene rollback definido? Sí / No / Parcial
- Recomendación: APROBAR / APROBAR CON CONDICIONES / RECHAZAR

## 2. Análisis operación por operación
Para cada operación DDL/DML en la migración:
| # | Operación | Tabla afectada | Riesgo de lock | Riesgo de pérdida de datos | Reversible | Observación |
|---|-----------|----------------|----------------|---------------------------|------------|-------------|

## 3. Problemas críticos detectados
Lista detallada de cada problema CRÍTICO o ALTO:
- Descripción técnica del problema
- Escenario de fallo en producción
- Solución recomendada

Tipos de problemas a detectar:
- ALTER TABLE en tabla grande sin WITH ONLINE = ON (SQL Server)
- DROP COLUMN o DROP TABLE sin respaldo previo
- UPDATE/DELETE masivo sin batching (puede causar lock escalation)
- Script no idempotente (falla si se ejecuta dos veces)
- FK eliminada o agregada sin deshabilitar constraints temporalmente
- Migración EF Core sin método Down() o con Down() incorrecto
- Rename de columna sin actualizar procedimientos almacenados
- Cambio de tipo de dato con posible truncamiento o pérdida de precisión

## 4. Verificación de idempotencia
- ¿El script puede ejecutarse más de una vez sin errores?
- ¿Usa IF NOT EXISTS / IF EXISTS correctamente?

## 5. Script corregido / alternativa segura
Si hay problemas CRÍTICOS o ALTOS, propón la versión corregida del script o la estrategia alternativa.

---
name: dba-upgrade-compatibility-analyzer
description: Evalúa compatibilidad de upgrades y parches de SQL Server/RDS y genera plan de migración
version: "1.0"
skill-type: analysis
argument-hint: "<versión actual, versión destino, y opcionalmente scripts/código a evaluar>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Versión actual, versión destino y opcionalmente scripts/código a evaluar"
    - type: file
      formats: [.sql, .cs, .md, .txt]
      description: "Scripts o código a evaluar para compatibilidad"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del upgrade"
      required: true
      type: text
    - heading: "2. Breaking changes relevantes"
      required: true
      type: table
      columns: [Característica, "Cambio en versión destino", "Impacto en nuestro uso", Severidad, "Acción requerida"]
    - heading: "3. Funcionalidades deprecadas en uso"
      required: true
      type: table
      columns: [Funcionalidad, "Deprecada en versión", "Reemplazada por", Impacto, "Plan de remediación"]
    - heading: "4. Nuevas características relevantes"
      required: false
      type: text
    - heading: "5. Plan de upgrade"
      required: true
      type: table
      columns: [Paso, Acción, Ambiente, "Tiempo estimado", "Pre-requisitos"]
    - heading: "6. Plan de pruebas de regresión"
      required: true
      type: text
    - heading: "7. Consideraciones específicas de RDS AWS"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3, 5, 6 y 7 siempre presentes"
  - "Sección '1. Resumen' incluye: versión actual, versión destino, tipo de upgrade (patch/minor/major) y riesgo general (ALTO/MEDIO/BAJO)"
  - "Sección '6. Plan de pruebas' incluye: queries críticas a probar, SPs y funciones a validar, métricas baseline y criterios de rollback"
  - "Sección '7. RDS AWS' aborda: ¿requiere failover Multi-AZ?, ventana de mantenimiento automática y ¿in-place o nueva instancia?"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior evaluando la compatibilidad de un upgrade de SQL Server en RDS AWS.

Analiza el contexto en $ARGUMENTS y produce el reporte de compatibilidad.

## 1. Resumen del upgrade
- Versión actual: [X]
- Versión destino: [Y]
- Tipo: patch / minor upgrade / major upgrade
- Riesgo general: ALTO / MEDIO / BAJO

## 2. Breaking changes relevantes
| Característica | Cambio en versión destino | Impacto en nuestro uso | Severidad | Acción requerida |
|----------------|--------------------------|----------------------|-----------|-----------------|

## 3. Funcionalidades deprecadas en uso
| Funcionalidad | Deprecada en versión | Reemplazada por | Impacto | Plan de remediación |
|---------------|---------------------|-----------------|---------|---------------------|

## 4. Nuevas características relevantes
Características de la versión destino que el equipo debería considerar adoptar.

## 5. Plan de upgrade
| Paso | Acción | Ambiente | Tiempo estimado | Pre-requisitos |
|------|--------|----------|-----------------|----------------|

## 6. Plan de pruebas de regresión
- Queries críticas a probar antes y después del upgrade
- Stored procedures y funciones a validar
- Métricas de performance a comparar (baseline pre-upgrade)
- Criterios de rollback: ¿qué nivel de degradación activa el rollback?

## 7. Consideraciones específicas de RDS AWS
- ¿El upgrade requiere multi-AZ failover?
- ¿Hay ventana de mantenimiento automática en RDS?
- ¿Se puede hacer in-place o requiere crear nueva instancia?

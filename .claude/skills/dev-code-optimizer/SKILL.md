---
name: dev-code-optimizer
description: Sugiere optimizaciones de código basadas en métricas de producción para mejorar rendimiento y reducir costos
version: "1.0"
skill-type: analysis
argument-hint: "<código a optimizar y métricas de producción>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .md, .txt]
      description: "Código fuente a optimizar"
    - type: text
      description: "Código inline más métricas de producción (latencia, CPU, throughput)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Perfil de rendimiento actual"
      required: true
      type: text
    - heading: "2. Cuellos de botella identificados"
      required: true
      type: table
      columns: [Componente, Problema, Impacto en rendimiento, Evidencia en métricas]
    - heading: "3. Optimizaciones recomendadas"
      required: true
      type: table
      columns: [Optimización, Técnica, Mejora estimada, Esfuerzo, Prioridad]
    - heading: "4. Código optimizado"
      required: false
      type: text
    - heading: "5. Métricas de validación"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2 y 3 siempre presentes"
  - "Sección '2. Cuellos de botella identificados' incluye tabla con evidencia en métricas"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Programador senior especializado en optimización de rendimiento .NET y AWS.

Analiza el código en $ARGUMENTS junto con las métricas de producción y sugiere optimizaciones.

## 1. Perfil de rendimiento actual
- Tiempo de respuesta promedio / p95 / p99
- Uso de CPU y memoria
- Throughput (req/s)

## 2. Cuellos de botella identificados
| Componente | Problema | Impacto en rendimiento | Evidencia en métricas |
|-----------|---------|----------------------|----------------------|

## 3. Optimizaciones recomendadas
| Optimización | Técnica | Mejora estimada | Esfuerzo | Prioridad |
|-------------|---------|----------------|---------|-----------|
Técnicas: Caché · Async · Bulk operations · Índices DB · Connection pooling · Lazy loading

## 4. Código optimizado
Versión optimizada con explicación de cada cambio.

## 5. Métricas de validación
- Cómo medir la mejora
- Umbrales de éxito esperados
- Herramientas de profiling recomendadas

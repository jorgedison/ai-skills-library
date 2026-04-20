---
name: arch-resilience-analyzer
description: Detecta puntos únicos de fallo y sugiere patrones de resiliencia para mejorar disponibilidad del sistema
version: "1.0"
skill-type: analysis
argument-hint: "<descripción de la arquitectura o diagrama de componentes>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción de la arquitectura o diagrama de componentes"
    - type: file
      formats: [.md, .txt, .yaml]
      description: "Documentación de arquitectura o configuración de infraestructura"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de componentes críticos"
      required: true
      type: table
      columns: [Componente, Criticidad, "SLA objetivo", "Estrategia HA actual"]
    - heading: "2. Puntos únicos de fallo (SPOF)"
      required: true
      type: table
      columns: ["SPOF identificado", "Impacto en caso de fallo", Probabilidad, Prioridad]
    - heading: "3. Patrones de resiliencia recomendados"
      required: true
      type: table
      columns: [Componente, "Patrón sugerido", "Implementación en .NET/AWS", Beneficio]
    - heading: "4. Análisis de cascada de fallos"
      required: true
      type: text
    - heading: "5. Configuraciones recomendadas"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '3. Patrones' evalúa: Circuit Breaker, Retry, Bulkhead, Timeout, Health Check, Failover, Cache-Aside"
  - "Sección '4. Cascada de fallos' incluye: escenarios de fallo en cadena, impacto máximo de fallo simple y estrategias de aislamiento"
  - "Sección '5. Configuraciones' detalla: timeouts y reintentos por servicio, health checks/liveness probes y configuración AWS para HA (Multi-AZ, Auto Scaling, Route 53)"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en sistemas resilientes y alta disponibilidad en AWS.

Analiza la arquitectura en $ARGUMENTS y detecta riesgos de disponibilidad.

## 1. Inventario de componentes críticos
| Componente | Criticidad | SLA objetivo | Estrategia HA actual |
|------------|-----------|-------------|---------------------|

## 2. Puntos únicos de fallo (SPOF)
| SPOF identificado | Impacto en caso de fallo | Probabilidad | Prioridad |
|------------------|------------------------|-------------|-----------|

## 3. Patrones de resiliencia recomendados
| Componente | Patrón sugerido | Implementación en .NET/AWS | Beneficio |
|------------|----------------|--------------------------|-----------|
Patrones: Circuit Breaker · Retry · Bulkhead · Timeout · Health Check · Failover · Cache-Aside

## 4. Análisis de cascada de fallos
- Escenarios de fallo en cadena identificados
- Impacto máximo de un fallo simple
- Estrategias de aislamiento

## 5. Configuraciones recomendadas
- Timeouts y reintentos por servicio
- Health checks y liveness probes
- Configuración de AWS para HA (Multi-AZ, Auto Scaling, Route 53)

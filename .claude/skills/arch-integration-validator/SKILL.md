---
name: arch-integration-validator
description: Detecta problemas de integración entre servicios y componentes validando contratos y manejo de errores
version: "1.0"
skill-type: analysis
argument-hint: "<código de integración o descripción de los componentes a integrar>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .yaml, .md, .txt]
      description: "Código de integración o descripción de los componentes a integrar"
    - type: text
      description: "Descripción de la integración inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Mapa de integración"
      required: true
      type: text
    - heading: "2. Problemas de contrato detectados"
      required: true
      type: table
      columns: [Problema, "Componente origen", "Componente destino", Severidad, Corrección]
    - heading: "3. Manejo de errores en fronteras"
      required: true
      type: table
      columns: ["Escenario de fallo", "Comportamiento actual", "Patrón sugerido", Prioridad]
    - heading: "4. Problemas de compatibilidad"
      required: false
      type: text
    - heading: "5. Recomendaciones"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '1. Mapa' incluye: componentes/servicios involucrados, protocolo de comunicación (REST/gRPC/mensajería/evento) y dirección del flujo"
  - "Sección '3. Manejo de errores' evalúa patrones: Circuit Breaker, Retry con backoff, Fallback, Timeout, Dead Letter Queue"
  - "Sección '5. Recomendaciones' incluye: patrones de resiliencia, tests de contrato sugeridos y configuraciones de timeout y retry"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en integración de sistemas y arquitecturas distribuidas.

Analiza la integración descrita en $ARGUMENTS y detecta problemas potenciales.

## 1. Mapa de integración
- Componentes/servicios involucrados
- Protocolo de comunicación: REST | gRPC | mensajería | evento
- Dirección del flujo de datos

## 2. Problemas de contrato detectados
| Problema | Componente origen | Componente destino | Severidad | Corrección |
|----------|------------------|-------------------|-----------|-----------|

## 3. Manejo de errores en fronteras
| Escenario de fallo | Comportamiento actual | Patrón sugerido | Prioridad |
|-------------------|----------------------|-----------------|-----------|
Patrones: Circuit Breaker · Retry con backoff · Fallback · Timeout · Dead Letter Queue

## 4. Problemas de compatibilidad
- Incompatibilidades de versión
- Cambios breaking en contratos
- Inconsistencias de modelos

## 5. Recomendaciones
- Patrones de resiliencia a implementar
- Tests de contrato sugeridos
- Configuraciones de timeout y retry recomendadas

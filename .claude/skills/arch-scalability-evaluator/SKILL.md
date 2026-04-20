---
name: arch-scalability-evaluator
description: Evalúa si la arquitectura soporta el crecimiento esperado detectando cuellos de botella de escalabilidad
version: "1.0"
skill-type: analysis
argument-hint: "<descripción de la arquitectura o código a evaluar>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción de la arquitectura o código a evaluar"
    - type: file
      formats: [.md, .txt, .cs, .yaml]
      description: "Documentación de arquitectura o código fuente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Perfil de carga esperado"
      required: true
      type: text
    - heading: "2. Análisis de escalabilidad por componente"
      required: true
      type: table
      columns: [Componente, "Estrategia actual", Escalabilidad, "Cuello de botella", Recomendación]
    - heading: "3. Puntos de saturación detectados"
      required: true
      type: text
    - heading: "4. Recomendaciones de escalabilidad"
      required: true
      type: table
      columns: [Componente, Acción, "Servicio AWS", Prioridad, Esfuerzo]
    - heading: "5. Plan de pruebas de carga"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '1. Perfil de carga' incluye: usuarios concurrentes estimados, volumen de transacciones/segundo y patrones de carga (pico, estable, estacional)"
  - "Sección '2. Análisis' clasifica estrategia como: Vertical | Horizontal | Auto-scaling | Serverless"
  - "Sección '5. Plan de pruebas' incluye: escenarios de prueba, herramientas recomendadas (k6, Gatling, Artillery) y umbrales de aceptación"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en arquitecturas escalables y sistemas de alta demanda en AWS.

Evalúa la escalabilidad de la arquitectura descrita en $ARGUMENTS.

## 1. Perfil de carga esperado
- Usuarios concurrentes estimados
- Volumen de transacciones por segundo
- Patrones de carga (pico, estable, estacional)

## 2. Análisis de escalabilidad por componente
| Componente | Estrategia actual | Escalabilidad | Cuello de botella | Recomendación |
|------------|------------------|---------------|-------------------|---------------|
Estrategia: Vertical | Horizontal | Auto-scaling | Serverless

## 3. Puntos de saturación detectados
- Recursos que saturarán primero bajo carga
- Estimación de límite de capacidad actual
- Impacto en SLAs al alcanzar el límite

## 4. Recomendaciones de escalabilidad
| Componente | Acción | Servicio AWS | Prioridad | Esfuerzo |
|------------|--------|-------------|-----------|---------|

## 5. Plan de pruebas de carga
- Escenarios de prueba sugeridos
- Herramientas recomendadas (k6, Gatling, Artillery)
- Umbrales de aceptación

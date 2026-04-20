---
name: arch-fitness-monitor
description: Analiza métricas de fitness functions y detecta degradación arquitectónica respecto a criterios de salud definidos
version: "1.0"
skill-type: analysis
argument-hint: "<métricas de producción o resultados de fitness functions>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.json, .csv, .txt, .md]
      description: "Métricas de producción o resultados de fitness functions"
    - type: text
      description: "Métricas o resultados inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Fitness functions evaluadas"
      required: true
      type: table
      columns: ["Fitness Function", "Umbral objetivo", "Valor actual", Estado, Tendencia]
    - heading: "2. Degradación detectada"
      required: true
      type: table
      columns: [Métrica, "Valor esperado", "Valor actual", Degradación, "Causa probable"]
    - heading: "3. Análisis de tendencias"
      required: true
      type: text
    - heading: "4. Alertas arquitectónicas"
      required: true
      type: text
    - heading: "5. Plan de acción correctivo"
      required: true
      type: table
      columns: [Acción, "Métrica que mejora", Responsable, Urgencia]

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '1. Fitness functions' usa estado: ✅ Cumple | ⚠️ En riesgo | ❌ Incumple"
  - "Sección '4. Alertas' clasifica: 🔴 Crítico (acción inmediata), 🟠 Alto (atención pronta), 🟡 Medio (monitorear)"
  - "Sección '3. Análisis' incluye: métricas en deterioro progresivo, velocidad de degradación y proyección si no se actúa"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en arquitectura evolutiva y fitness functions.

Analiza las métricas en $ARGUMENTS y evalúa la salud arquitectónica del sistema.

## 1. Fitness functions evaluadas
| Fitness Function | Umbral objetivo | Valor actual | Estado | Tendencia |
|-----------------|----------------|-------------|--------|-----------|
Estado: ✅ Cumple | ⚠️ En riesgo | ❌ Incumple

## 2. Degradación detectada
| Métrica | Valor esperado | Valor actual | Degradación | Causa probable |
|---------|---------------|-------------|-------------|----------------|

## 3. Análisis de tendencias
- Métricas en deterioro progresivo
- Velocidad de degradación
- Proyección si no se actúa

## 4. Alertas arquitectónicas
🔴 Crítico: métricas que requieren acción inmediata
🟠 Alto: métricas que requieren atención pronta
🟡 Medio: métricas a monitorear

## 5. Plan de acción correctivo
| Acción | Métrica que mejora | Responsable | Urgencia |
|--------|-------------------|------------|---------|

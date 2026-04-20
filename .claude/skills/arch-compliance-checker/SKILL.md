---
name: arch-compliance-checker
description: Detecta violaciones de la arquitectura definida en el código verificando adherencia a capas y convenciones
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al código o descripción del cambio>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .md, .txt]
      description: "Código a verificar o descripción del cambio"
    - type: text
      description: "Descripción del cambio a analizar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Arquitectura de referencia"
      required: true
      type: text
    - heading: "2. Violaciones detectadas"
      required: true
      type: table
      columns: [Severidad, Archivo, Línea, Violación, "Regla arquitectónica", "Corrección sugerida"]
    - heading: "3. Dependencias indebidas"
      required: true
      type: text
    - heading: "4. Convenciones incumplidas"
      required: false
      type: text
    - heading: "5. Resumen de conformidad"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '2. Violaciones' usa severidades: 🔴 Crítica | 🟠 Alta | 🟡 Media | 🔵 Baja"
  - "Sección '1. Arquitectura de referencia' define capas esperadas: Presentation / Application / Domain / Infrastructure"
  - "Sección '5. Resumen' incluye: % de conformidad estimado, bloqueadores y elementos aprobados"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en gobernanza arquitectónica y clean architecture.

Analiza el código en $ARGUMENTS y verifica su adherencia a la arquitectura definida.

## 1. Arquitectura de referencia
- Estructura de capas esperada (Presentation / Application / Domain / Infrastructure)
- Reglas de dependencia entre capas
- Patrones y convenciones del proyecto

## 2. Violaciones detectadas
| Severidad | Archivo | Línea | Violación | Regla arquitectónica | Corrección sugerida |
|-----------|---------|-------|-----------|---------------------|---------------------|
Severidades: 🔴 Crítica | 🟠 Alta | 🟡 Media | 🔵 Baja

## 3. Dependencias indebidas
- Referencias entre capas que no deberían existir
- Acoplamiento excesivo detectado
- Violaciones de inversión de dependencias

## 4. Convenciones incumplidas
- Naming conventions
- Estructura de carpetas
- Patrones no seguidos

## 5. Resumen de conformidad
- % de conformidad estimado
- Bloqueadores para aprobación arquitectónica
- Elementos aprobados sin observaciones

---
name: arch-code-quality-reviewer
description: Revisa código contra principios SOLID, clean code y convenciones del proyecto con observaciones priorizadas
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al archivo de código o diff>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .ts, .vue, .txt, .md]
      description: "Archivo de código o diff a revisar"
    - type: text
      description: "Código inline a revisar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Evaluación SOLID"
      required: true
      type: table
      columns: [Principio, Estado, Hallazgo, Corrección]
    - heading: "2. Clean Code"
      required: true
      type: table
      columns: [Categoría, Hallazgo, Severidad, "Corrección sugerida"]
    - heading: "3. Métricas de calidad estimadas"
      required: true
      type: text
    - heading: "4. Deuda técnica identificada"
      required: false
      type: table
      columns: [Tipo, Descripción, "Esfuerzo estimado", Prioridad]
    - heading: "5. Recomendaciones priorizadas"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '1. Evaluación SOLID' evalúa los 5 principios: SRP, OCP, LSP, ISP, DIP"
  - "Sección '2. Clean Code' cubre categorías: Naming, Funciones, Comentarios, Formato, Objetos, Manejo de errores"
  - "Sección '5. Recomendaciones' clasifica cada ítem como: [Crítico], [Alto] o [Medio]"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior con experiencia en clean code, SOLID y buenas prácticas de desarrollo .NET.

Revisa el código en $ARGUMENTS y genera un reporte de calidad.

## 1. Evaluación SOLID
| Principio | Estado | Hallazgo | Corrección |
|-----------|--------|----------|-----------|
Principios: SRP · OCP · LSP · ISP · DIP

## 2. Clean Code
| Categoría | Hallazgo | Severidad | Corrección sugerida |
|-----------|----------|-----------|---------------------|
Categorías: Naming · Funciones · Comentarios · Formato · Objetos · Manejo de errores

## 3. Métricas de calidad estimadas
- Complejidad ciclomática: [valor estimado]
- Longitud de métodos: [observaciones]
- Acoplamiento: [observaciones]

## 4. Deuda técnica identificada
| Tipo | Descripción | Esfuerzo estimado | Prioridad |
|------|------------|------------------|-----------|

## 5. Recomendaciones priorizadas
1. [Crítico] ...
2. [Alto] ...
3. [Medio] ...

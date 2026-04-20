---
name: dba-migration-order-analyzer
description: Analiza dependencias entre migraciones SQL Server y determina el orden seguro de ejecución
version: "1.0"
skill-type: analysis
argument-hint: "<directorio o lista de archivos de migración>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .sql, .txt, .md]
      description: "Directorio o lista de archivos de migración"
    - type: text
      description: "Lista de migraciones con sus dependencias inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de migraciones"
      required: true
      type: table
      columns: ["#", "Archivo / Nombre", "Objetos que crea/modifica", "Objetos de los que depende"]
    - heading: "2. Grafo de dependencias"
      required: true
      type: text
    - heading: "3. Orden de ejecución recomendado"
      required: true
      type: list
    - heading: "4. Conflictos o riesgos detectados"
      required: true
      type: text
    - heading: "5. Recomendaciones pre-ejecución"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '2. Grafo' expresa dependencias en texto: Migración A debe ejecutarse ANTES que B porque: [razón]"
  - "Sección '3. Orden' numera cada migración con justificación de posición"
  - "Sección '4. Conflictos' detecta: modificación del mismo objeto, dependencia de objeto no creado aún, y posibles dependencias circulares"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior analizando el orden de ejecución de migraciones antes del despliegue.

Analiza las migraciones en $ARGUMENTS y produce el plan de ejecución.

## 1. Inventario de migraciones
| # | Archivo / Nombre | Objetos que crea/modifica | Objetos de los que depende |
|---|-----------------|--------------------------|---------------------------|

## 2. Grafo de dependencias
Representa las dependencias detectadas:
- Migración A debe ejecutarse ANTES que B porque: [razón]
- Lista de dependencias circulares detectadas (si hay)

## 3. Orden de ejecución recomendado
Lista ordenada de migraciones en el orden seguro:
1. [Migración] — Razón de esta posición
2. [Migración] — Razón de esta posición
...

## 4. Conflictos o riesgos detectados
- ¿Hay migraciones que modifiquen el mismo objeto?
- ¿Hay migraciones que puedan fallar si se ejecutan en orden incorrecto?
- ¿Hay migración que asume la existencia de un objeto que otro script crea?

## 5. Recomendaciones pre-ejecución
- ¿Hay que deshabilitar FKs temporalmente?
- ¿Alguna migración requiere ventana de mantenimiento?
- ¿Se recomienda ejecutar en una transacción o por separado?

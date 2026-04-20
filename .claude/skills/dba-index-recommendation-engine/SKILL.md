---
name: dba-index-recommendation-engine
description: Detecta índices faltantes y redundantes en SQL Server y genera la estrategia de indexación
version: "1.0"
skill-type: advisory
argument-hint: "<archivo con queries frecuentes y/o definición de tablas con índices actuales>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.sql, .cs, .txt, .md]
      description: "Archivo con queries frecuentes y/o definición de tablas con índices actuales"
    - type: text
      description: "Queries frecuentes y/o definición de tablas inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Estado actual de índices"
      required: true
      type: table
      columns: [Tabla, "Índice existente", Tipo, Columnas, "Uso estimado", Estado]
    - heading: "2. Índices faltantes detectados"
      required: true
      type: table
      columns: [Query, Tabla, "Columnas KEY sugeridas", "Columnas INCLUDE sugeridas", "Impacto estimado", Justificación]
    - heading: "3. Índices a eliminar"
      required: false
      type: table
      columns: [Tabla, Índice, "Motivo de eliminación", "Riesgo de eliminarlo", "Script DROP"]
    - heading: "4. Scripts de implementación"
      required: true
      type: text
    - heading: "5. Estrategia de mantenimiento"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 4 y 5 siempre presentes"
  - "Sección '1. Estado actual' clasifica índices como: USADO | REDUNDANTE | DUPLICADO | NEVER_USED"
  - "Sección '4. Scripts' incluye CREATE INDEX con nombre estándar IX_[Tabla]_[Columnas] y WITH ONLINE = ON donde aplique"
  - "Sección '5. Mantenimiento' recomienda REBUILD vs REORGANIZE y frecuencia según fragmentación esperada"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior especializado en SQL Server y estrategia de indexación.

Analiza el contenido en $ARGUMENTS y produce la estrategia de indexación.

## 1. Estado actual de índices
Para cada tabla analizada:
| Tabla | Índice existente | Tipo | Columnas | Uso estimado | Estado |
|-------|-----------------|------|----------|--------------|--------|
Estado: USADO | REDUNDANTE | DUPLICADO | NEVER_USED

## 2. Índices faltantes detectados
Para cada consulta analizada que se beneficiaría de un índice nuevo:
| Query | Tabla | Columnas KEY sugeridas | Columnas INCLUDE sugeridas | Impacto estimado | Justificación |
|-------|-------|----------------------|--------------------------|-----------------|---------------|

## 3. Índices a eliminar
| Tabla | Índice | Motivo de eliminación | Riesgo de eliminarlo | Script DROP |
|-------|--------|----------------------|---------------------|-------------|

## 4. Scripts de implementación

### Índices a CREAR
Para cada índice nuevo, script con:
- Nombre siguiendo el estándar: IX_[Tabla]_[Columnas]
- WITH (ONLINE = ON) donde aplique para SQL Server Enterprise
- FILLFACTOR recomendado
- Comentario explicando el propósito

### Índices a ELIMINAR
Scripts DROP INDEX en orden seguro.

## 5. Estrategia de mantenimiento
- Recomendación de REBUILD vs REORGANIZE según fragmentación esperada
- Frecuencia de mantenimiento recomendada
- Actualización de estadísticas asociada

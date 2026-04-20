---
name: dba-schema-drift-detector
description: Detecta diferencias entre el esquema esperado y el esquema real en producción o staging
version: "1.0"
skill-type: analysis
argument-hint: "<script del esquema esperado y/o output del esquema actual>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.sql, .txt, .md]
      description: "Script del esquema esperado y/o output del esquema actual"
    - type: text
      description: "Descripción inline de las diferencias de esquema observadas"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen de drift detectado"
      required: true
      type: text
    - heading: "2. Diferencias detectadas"
      required: true
      type: table
      columns: [Tipo, Objeto, "Ambiente esperado", "Ambiente real", Impacto, Acción]
    - heading: "3. Análisis de causa"
      required: true
      type: text
    - heading: "4. Plan de corrección"
      required: true
      type: text
    - heading: "5. Recomendaciones de proceso"
      required: false
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 4 siempre presentes"
  - "Sección '1. Resumen' incluye: ¿Hay diferencias?, cantidad de objetos con diferencias, severidad (CRÍTICA/ALTA/MEDIA/BAJA) y ¿ambiente sincronizado con migraciones?"
  - "Sección '2. Diferencias' usa tipos: OBJETO_FALTANTE, OBJETO_EXTRA, COLUMNA_DIFERENTE, INDICE_DIFERENTE, CONSTRAINT_DIFERENTE, DATO_FALTANTE"
  - "Sección '4. Plan de corrección' incluye script SQL en orden seguro (respetando dependencias FK) con comentarios y validaciones previas"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior detectando desviaciones de esquema entre ambientes.

Compara los esquemas en $ARGUMENTS y produce el reporte de drift.

## 1. Resumen de drift detectado
- ¿Hay diferencias entre el esquema esperado y el real? Sí / No
- Cantidad de objetos con diferencias: N
- Severidad del drift: CRÍTICA / ALTA / MEDIA / BAJA
- ¿El ambiente está sincronizado con las migraciones de código? Sí / No / Parcial

## 2. Diferencias detectadas
| Tipo | Objeto | Ambiente esperado | Ambiente real | Impacto | Acción |
|------|--------|------------------|---------------|---------|--------|

Tipos de diferencias:
- OBJETO_FALTANTE: tabla/índice/FK que debería existir y no existe
- OBJETO_EXTRA: tabla/índice/SP que existe en el ambiente pero no debería
- COLUMNA_DIFERENTE: tipo de dato, nullabilidad o default diferente
- INDICE_DIFERENTE: columnas, INCLUDE o propiedades del índice diferentes
- CONSTRAINT_DIFERENTE: FK, CHECK o DEFAULT diferente
- DATO_FALTANTE: fila de tabla de configuración que falta en el ambiente

## 3. Análisis de causa
Para cada diferencia:
- ¿Por qué existe esta diferencia?
- ¿Es resultado de un cambio manual en el ambiente?
- ¿Hay una migración que no se ejecutó?

## 4. Plan de corrección
Script SQL para sincronizar el ambiente real con el esperado:
- En orden seguro (respetando dependencias FK)
- Con comentarios explicando cada paso
- Con validaciones previas a cada cambio crítico

## 5. Recomendaciones de proceso
Para evitar drift en el futuro:
- Controles a agregar al pipeline CI/CD
- Políticas de acceso directo a producción

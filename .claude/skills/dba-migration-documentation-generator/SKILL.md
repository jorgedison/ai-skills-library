---
name: dba-migration-documentation-generator
description: Genera documentación formal del cambio de base de datos para change management y trazabilidad
version: "1.0"
skill-type: generation
argument-hint: "<archivo de migración y/o PBI relacionado>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .sql, .md, .txt]
      description: "Archivo de migración y/o PBI relacionado"
    - type: text
      description: "Descripción inline de la migración y PBI asociado"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Documento de Cambio de Base de Datos"
      required: true
      type: text

acceptance-criteria:
  - "Sección 'Documento de Cambio de Base de Datos' siempre presente"
  - "Documento incluye Encabezado con: Fecha, Versión de migración, PBI asociado, DBA responsable, Ambiente destino"
  - "Sub-secciones 1 a 8 siempre presentes: Resumen ejecutivo, Objetos afectados, Impacto en datos existentes, Dependencias, Plan de ejecución, Plan de rollback, Validaciones post-despliegue, Ventana de mantenimiento"
  - "Secciones Plan de ejecución y Plan de rollback en formato tabla con: Paso, Acción, Tiempo estimado, Responsable"
  - "Output escrito en español"
---

Actúa como DBA senior documentando un cambio de base de datos para el proceso de change management.

Genera la documentación del cambio basándote en $ARGUMENTS.

## Documento de Cambio de Base de Datos

### Encabezado
- Fecha: [fecha]
- Versión de migración: [nombre/número del archivo]
- PBI asociado: [número]
- DBA responsable: [completar]
- Ambiente destino: [Staging / Producción]

### 1. Resumen ejecutivo
Descripción en 2-3 líneas de qué cambia y por qué (en lenguaje de negocio, no técnico).

### 2. Objetos afectados
| Objeto | Tipo | Tipo de cambio | Descripción del cambio |
|--------|------|----------------|----------------------|

### 3. Impacto en datos existentes
- ¿Se modifican datos existentes? Sí / No
- ¿Se eliminan datos? Sí / No
- Descripción del impacto: [detalle]
- Cantidad estimada de filas afectadas: [N]

### 4. Dependencias
- Otros objetos que dependen de los objetos modificados
- Servicios o aplicaciones que pueden verse afectados

### 5. Plan de ejecución
| Paso | Acción | Tiempo estimado | Responsable |
|------|--------|-----------------|-------------|

### 6. Plan de rollback
| Paso | Acción de rollback | Tiempo estimado | Condición de activación |
|------|-------------------|-----------------|------------------------|

### 7. Validaciones post-despliegue
Lista de validaciones que confirman el éxito del cambio.

### 8. Ventana de mantenimiento
- ¿Requiere downtime? Sí / No / Condicional
- Duración estimada: [X minutos]
- Hora recomendada: [si requiere mantenimiento]

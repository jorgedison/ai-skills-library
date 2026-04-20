---
name: ba-process-update-documenter
description: Actualiza la documentación de procesos de negocio reflejando los cambios implementados en el sistema tras un sprint o release
version: "1.0"
skill-type: generation
argument-hint: "<descripción de los cambios implementados en el sprint/release> | <proceso original a actualizar>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Descripción de cambios implementados en el sprint/release y/o proceso original a actualizar"
    - type: text
      description: "Descripción inline de los cambios y del proceso afectado"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Control de cambios del documento"
      required: true
      type: table
      columns: [Atributo, Detalle]
    - heading: "2. Resumen de cambios implementados"
      required: true
      type: table
      columns: [PBI, "Cambio implementado", "Sección del proceso afectada"]
    - heading: "3. Proceso actualizado (TO-BE vigente)"
      required: true
      type: text
    - heading: "4. Comparativa de cambios"
      required: true
      type: table
      columns: [Sección, "Versión anterior", "Versión actualizada", "Tipo de cambio"]
    - heading: "5. Reglas de negocio actualizadas"
      required: false
      type: table
      columns: ["ID Regla", "Versión anterior", "Versión actualizada", "Motivo del cambio"]
    - heading: "6. Actores y roles actualizados"
      required: false
      type: table
      columns: [Cambio, Descripción, Impacto]
    - heading: "7. Integraciones y sistemas afectados"
      required: false
      type: table
      columns: [Sistema, "Cambio en la integración", Estado]
    - heading: "8. Impacto en material de capacitación"
      required: true
      type: checklist
    - heading: "9. Distribución del documento actualizado"
      required: false
      type: table
      columns: [Destinatario, Rol, "Fecha de envío"]

acceptance-criteria:
  - "Secciones 1, 2, 3, 4 y 8 siempre presentes"
  - "Sección '3. Proceso actualizado' incluye flujo BPMN en texto con los cambios reflejados"
  - "Sección '4. Comparativa' clasifica cada cambio como: Modificado / Nuevo / Eliminado"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en mantenimiento de documentación funcional.

Actualiza la documentación del proceso descrito en $ARGUMENTS reflejando los cambios implementados.

## 1. Control de cambios del documento
| Atributo | Detalle |
|----------|---------|
| Proceso actualizado | |
| Versión anterior | |
| Nueva versión | |
| Sprint / Release | |
| Fecha | |
| Motivo del cambio | |

## 2. Resumen de cambios implementados
Lista de cambios del sprint que impactan la documentación del proceso:
| PBI | Cambio implementado | Sección del proceso afectada |
|-----|--------------------|-----------------------------|

## 3. Proceso actualizado (TO-BE vigente)

### Descripción actualizada del proceso
[Versión completa actualizada del proceso con los cambios incorporados]

### Flujo actualizado
```
[Inicio] → [Paso 1 actualizado] → [Paso 2 nuevo] → [Paso 3] → [Fin]
```

## 4. Comparativa de cambios
| Sección | Versión anterior | Versión actualizada | Tipo de cambio |
|---------|-----------------|--------------------| ---------------|
| | | | Modificado / Nuevo / Eliminado |

## 5. Reglas de negocio actualizadas
| ID Regla | Versión anterior | Versión actualizada | Motivo del cambio |
|----------|-----------------|--------------------|--------------------|

## 6. Actores y roles actualizados
| Cambio | Descripción | Impacto |
|--------|-------------|---------|

## 7. Integraciones y sistemas afectados
| Sistema | Cambio en la integración | Estado |
|---------|------------------------|--------|

## 8. Impacto en material de capacitación
- [ ] Guía de usuario requiere actualización — Secciones: [X, Y]
- [ ] Material de capacitación requiere actualización
- [ ] FAQ debe actualizarse

## 9. Distribución del documento actualizado
| Destinatario | Rol | Fecha de envío |
|-------------|-----|----------------|

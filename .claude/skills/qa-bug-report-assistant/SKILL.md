---
name: qa-bug-report-assistant
description: Estructura reportes de bugs con pasos de reproducción, evidencias y clasificación estandarizada
version: "1.0"
skill-type: generation
argument-hint: "<descripción informal del bug encontrado>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción informal del bug encontrado"
    - type: file
      formats: [.md, .txt]
      description: "Notas o descripción del bug"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Clasificación"
      required: true
      type: table
      columns: [Campo, Valor]
    - heading: "Descripción"
      required: true
      type: text
    - heading: "Pasos para reproducir"
      required: true
      type: list
    - heading: "Resultado esperado"
      required: true
      type: text
    - heading: "Resultado obtenido"
      required: true
      type: text
    - heading: "Datos de prueba usados"
      required: false
      type: text
    - heading: "Impacto"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 'Clasificación', 'Descripción', 'Pasos para reproducir', 'Resultado esperado', 'Resultado obtenido' e 'Impacto' siempre presentes"
  - "Sección 'Clasificación' incluye Severidad (Crítica/Alta/Media/Baja), Prioridad, Tipo y Módulo"
  - "Resumen del bug en una línea al inicio del reporte"
  - "Output escrito en español"
---

Actúa como Analista de Calidad senior especializado en documentación de defectos.

Genera un reporte de bug estructurado basado en la descripción en $ARGUMENTS.

## Bug Report

**Resumen:** [Título descriptivo del bug en una línea]

### Clasificación
| Campo | Valor |
|-------|-------|
| **Severidad** | Crítica / Alta / Media / Baja |
| **Prioridad** | Urgente / Alta / Normal / Baja |
| **Tipo** | Funcional / UI / Rendimiento / Seguridad / Datos |
| **Módulo** | [módulo afectado] |

### Descripción
Descripción técnica del comportamiento incorrecto.

### Pasos para reproducir
1. [Paso 1]
2. [Paso 2]
3. [Paso N]

### Resultado esperado
Comportamiento correcto que debería ocurrir.

### Resultado obtenido
Comportamiento incorrecto que se observa.

### Datos de prueba usados
Datos específicos que reproducen el bug.

### Impacto
Descripción del impacto en el usuario/negocio.

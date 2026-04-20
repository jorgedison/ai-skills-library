---
name: ba-requirements-change-impact-analyzer
description: Evalúa el impacto de un cambio de requerimiento en PBIs existentes, procesos documentados y funcionalidades en desarrollo
version: "1.0"
skill-type: analysis
argument-hint: "<descripción del cambio de requerimiento solicitado> | <contexto del módulo afectado>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Descripción del cambio solicitado y contexto del módulo afectado"
    - type: text
      description: "Descripción inline del cambio de requerimiento y módulo afectado"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Descripción del cambio"
      required: true
      type: text
    - heading: "2. Clasificación del cambio"
      required: true
      type: table
      columns: [Dimensión, Evaluación]
    - heading: "3. PBIs afectados"
      required: true
      type: table
      columns: [PBI, Título, "Tipo de impacto", "Descripción del cambio requerido", "Esfuerzo adicional estimado"]
    - heading: "4. Impacto en procesos documentados"
      required: true
      type: table
      columns: ["Proceso / Flujo", "Sección afectada", "Cambio requerido en la documentación"]
    - heading: "5. Impacto en reglas de negocio"
      required: true
      type: table
      columns: ["Regla de negocio", "Cambio requerido", "Nueva versión de la regla"]
    - heading: "6. Impacto en otros módulos o funcionalidades"
      required: false
      type: table
      columns: ["Módulo / Funcionalidad", "Tipo de impacto", "Acción requerida"]
    - heading: "7. Impacto técnico estimado (preliminar)"
      required: true
      type: table
      columns: [Capa, Impacto, Descripción]
    - heading: "8. Opciones de implementación"
      required: true
      type: table
      columns: [Opción, Descripción, Pros, Contras, Esfuerzo]
    - heading: "9. Recomendación"
      required: true
      type: text
    - heading: "10. Decisión requerida"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 5, 7, 8, 9 y 10 siempre presentes"
  - "Sección '2. Clasificación' incluye filas: Tipo, Urgencia, Impacto estimado, ¿Requiere re-estimación?, ¿Afecta al sprint actual?"
  - "Sección '3. PBIs afectados' clasifica cada PBI como: Modificar / Dividir / Eliminar / Crear nuevo"
  - "Sección '10. Decisión requerida' incluye fecha límite y consecuencias de no decidir a tiempo"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en gestión de cambios de requerimientos.

Analiza el impacto del cambio descrito en $ARGUMENTS.

## 1. Descripción del cambio
- **Requerimiento original:** [qué decía antes]
- **Cambio solicitado:** [qué se quiere cambiar]
- **Solicitante:** [quién lo solicita]
- **Justificación de negocio:** [por qué se necesita]

## 2. Clasificación del cambio
| Dimensión | Evaluación |
|-----------|-----------|
| Tipo | Nuevo requerimiento / Modificación / Eliminación |
| Urgencia | Alta / Media / Baja |
| Impacto estimado | Alto / Medio / Bajo |
| ¿Requiere re-estimación? | Sí / No |
| ¿Afecta al sprint actual? | Sí / No |

## 3. PBIs afectados
| PBI | Título | Tipo de impacto | Descripción del cambio requerido | Esfuerzo adicional estimado |
|-----|--------|----------------|----------------------------------|----------------------------|
| | | Modificar / Dividir / Eliminar / Crear nuevo | | |

## 4. Impacto en procesos documentados
| Proceso / Flujo | Sección afectada | Cambio requerido en la documentación |
|----------------|-----------------|--------------------------------------|

## 5. Impacto en reglas de negocio
| Regla de negocio | Cambio requerido | Nueva versión de la regla |
|-----------------|-----------------|--------------------------|

## 6. Impacto en otros módulos o funcionalidades
| Módulo / Funcionalidad | Tipo de impacto | Acción requerida |
|------------------------|----------------|-----------------|

## 7. Impacto técnico estimado (preliminar)
| Capa | Impacto | Descripción |
|------|---------|-------------|
| Base de datos | Alto / Medio / Bajo / Ninguno | |
| Backend | | |
| Frontend | | |
| Integraciones | | |

## 8. Opciones de implementación
| Opción | Descripción | Pros | Contras | Esfuerzo |
|--------|-------------|------|---------|---------|

## 9. Recomendación
- **Opción recomendada:** [nombre]
- **Justificación:**
- **Impacto en el timeline:** [efecto en el sprint/release actual]

## 10. Decisión requerida
- Aprobación del PO: Sí/No
- Fecha límite para decidir: [fecha] (para no impactar el sprint)
- Implicaciones de no decidir a tiempo: [consecuencias]

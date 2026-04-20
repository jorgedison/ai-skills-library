---
name: ba-requirements-document-generator
description: Genera documentos de requerimientos funcionales y no funcionales estructurados a partir de notas, entrevistas o descripciones
version: "1.0"
skill-type: generation
argument-hint: "<notas de entrevista, descripción del módulo o PBI de alto nivel>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Notas de entrevista, descripción del módulo o PBI de alto nivel"
    - type: text
      description: "Descripción inline del módulo o funcionalidades a documentar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Introducción"
      required: true
      type: text
    - heading: "2. Descripción general del sistema"
      required: true
      type: text
    - heading: "3. Requerimientos funcionales"
      required: true
      type: text
    - heading: "4. Requerimientos no funcionales"
      required: true
      type: table
      columns: [ID, Categoría, Requerimiento, Métrica, Prioridad]
    - heading: "5. Requerimientos de interfaz"
      required: true
      type: text
    - heading: "6. Restricciones y supuestos"
      required: true
      type: text
    - heading: "7. Matriz de trazabilidad"
      required: true
      type: table
      columns: ["ID Requerimiento", "Origen (entrevista/doc)", "PBI relacionado", "Caso de prueba"]
    - heading: "8. Criterios de aceptación del documento"
      required: true
      type: checklist
    - heading: "9. Historial de cambios"
      required: true
      type: table
      columns: [Versión, Fecha, Autor, Cambio]

acceptance-criteria:
  - "Secciones 1 a 9 siempre presentes"
  - "Documento incluye bloque de cabecera: Módulo, Versión, Fecha, Estado"
  - "Sección '3. Requerimientos funcionales' usa IDs formato RF-NNN con Descripción, Actor, Precondición, Flujo principal, Flujos alternativos, Postcondición y Criterios de aceptación"
  - "Sección '4. Requerimientos no funcionales' incluye filas: Rendimiento, Seguridad, Usabilidad, Disponibilidad"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en documentación formal de requerimientos.

Genera el documento de requerimientos para $ARGUMENTS.

## Documento de Requerimientos Funcionales
**Módulo:** [nombre]
**Versión:** 1.0
**Fecha:** [fecha actual]
**Estado:** Borrador

---

## 1. Introducción
### 1.1 Propósito
### 1.2 Alcance
### 1.3 Definiciones y acrónimos
### 1.4 Referencias

## 2. Descripción general del sistema
- Contexto del módulo dentro del sistema mayor
- Usuarios del sistema
- Restricciones generales

## 3. Requerimientos funcionales

Para cada requerimiento:

### RF-001: [Nombre del requerimiento]
- **Descripción:** Qué debe hacer el sistema
- **Actor:** Quién lo ejecuta
- **Precondición:** Estado previo necesario
- **Flujo principal:**
  1. Paso 1
  2. Paso 2
- **Flujos alternativos:**
  - FA-1: [descripción del flujo alternativo]
- **Postcondición:** Estado resultante
- **Reglas de negocio aplicables:** RN-XXX
- **Prioridad:** Alta / Media / Baja
- **Criterios de aceptación:**
  - [ ] CA-001: [criterio verificable]

## 4. Requerimientos no funcionales
| ID | Categoría | Requerimiento | Métrica | Prioridad |
|----|-----------|--------------|---------|-----------|
| RNF-001 | Rendimiento | | | |
| RNF-002 | Seguridad | | | |
| RNF-003 | Usabilidad | | | |
| RNF-004 | Disponibilidad | | | |

## 5. Requerimientos de interfaz
### 5.1 Interfaces de usuario
### 5.2 Interfaces con sistemas externos
| Sistema | Tipo de integración | Datos intercambiados | Frecuencia |
|---------|--------------------|--------------------|-----------|

## 6. Restricciones y supuestos
### Restricciones
### Supuestos

## 7. Matriz de trazabilidad
| ID Requerimiento | Origen (entrevista/doc) | PBI relacionado | Caso de prueba |
|-----------------|------------------------|----------------|----------------|

## 8. Criterios de aceptación del documento
- [ ] Todos los requerimientos tienen criterios de aceptación verificables
- [ ] Todas las reglas de negocio están referenciadas
- [ ] Revisado y aprobado por PO/stakeholder

## 9. Historial de cambios
| Versión | Fecha | Autor | Cambio |
|---------|-------|-------|--------|

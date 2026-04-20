---
name: ba-uat-scenario-generator
description: Genera escenarios de prueba UAT basados en requerimientos y criterios de aceptación con datos de ejemplo para el cliente
version: "1.0"
skill-type: generation
argument-hint: "<PBI, requerimientos o funcionalidad a validar en UAT>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "PBI, requerimientos o funcionalidad a validar en UAT"
    - type: text
      description: "Descripción inline de la funcionalidad a validar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Objetivo de las pruebas UAT"
      required: true
      type: text
    - heading: "2. Precondiciones del ambiente"
      required: true
      type: checklist
    - heading: "3. Participantes requeridos"
      required: true
      type: table
      columns: [Rol, "Responsabilidad en las pruebas"]
    - heading: "4. Escenarios de prueba UAT"
      required: true
      type: text
    - heading: "5. Datos de prueba sugeridos"
      required: true
      type: table
      columns: [Campo, "Valor válido de ejemplo", "Valor inválido de ejemplo", "Caso borde"]
    - heading: "6. Criterios de aceptación UAT"
      required: true
      type: checklist
    - heading: "7. Registro de defectos UAT"
      required: true
      type: table
      columns: ["#", Escenario, "Descripción del defecto", Severidad, Estado]
    - heading: "8. Firma de aceptación"
      required: true
      type: table
      columns: [Rol, Nombre, Fecha, Resultado]

acceptance-criteria:
  - "Secciones 1 a 8 siempre presentes"
  - "Documento incluye bloque de cabecera: Funcionalidad, Versión del sistema, Fecha de pruebas, Ambiente"
  - "Sección '4. Escenarios de prueba UAT' incluye al menos: flujo principal (UAT-001), flujo alternativo (UAT-002), validación de regla de negocio (UAT-003) y caso de error (UAT-004)"
  - "Cada escenario incluye tabla con columnas: Paso, Acción del usuario, Datos de entrada, Resultado esperado, ¿Conforme?, Observaciones"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en diseño y facilitación de pruebas de aceptación del usuario.

Genera los escenarios UAT para $ARGUMENTS.

## Guía de Pruebas UAT
**Funcionalidad:** [nombre]
**Versión del sistema:** [versión]
**Fecha de pruebas:** [fecha]
**Ambiente:** UAT

---

## 1. Objetivo de las pruebas UAT
Qué debe validar el usuario de negocio al finalizar estas pruebas.

## 2. Precondiciones del ambiente
- [ ] Ambiente UAT disponible y configurado
- [ ] Datos de prueba cargados
- [ ] Accesos y permisos configurados para los usuarios participantes
- [ ] [precondición específica del módulo]

## 3. Participantes requeridos
| Rol | Responsabilidad en las pruebas |
|-----|-------------------------------|

---

## 4. Escenarios de prueba UAT

### Escenario UAT-001: [Nombre del flujo principal]
**Objetivo:** Validar que [descripción del objetivo de negocio]
**Actor:** [quién ejecuta]
**Prioridad:** Alta / Media / Baja

| Paso | Acción del usuario | Datos de entrada | Resultado esperado | ¿Conforme? | Observaciones |
|------|-------------------|-----------------|-------------------|-----------|--------------|
| 1 | | | | ✅ / ❌ | |
| 2 | | | | | |
| 3 | | | | | |

**Resultado final esperado:** [descripción del estado del sistema al finalizar]

---

### Escenario UAT-002: [Nombre del flujo alternativo]
[misma estructura]

---

### Escenario UAT-003: [Validación de regla de negocio crítica]
[misma estructura]

---

### Escenario UAT-004: [Caso de error esperado]
**Objetivo:** Validar que el sistema maneja correctamente [situación de error]
[misma estructura]

---

## 5. Datos de prueba sugeridos
| Campo | Valor válido de ejemplo | Valor inválido de ejemplo | Caso borde |
|-------|------------------------|--------------------------|-----------|

## 6. Criterios de aceptación UAT
- [ ] Todos los escenarios de flujo principal ejecutados sin errores
- [ ] Mensajes de error comprensibles para el usuario final
- [ ] Rendimiento aceptable (tiempo de respuesta < X segundos)
- [ ] [criterio específico del negocio]

## 7. Registro de defectos UAT
| # | Escenario | Descripción del defecto | Severidad | Estado |
|---|-----------|------------------------|-----------|--------|

## 8. Firma de aceptación
| Rol | Nombre | Fecha | Resultado |
|-----|--------|-------|-----------|
| Usuario de negocio | | | ✅ Aprobado / ❌ Rechazado |
| Product Owner | | | |

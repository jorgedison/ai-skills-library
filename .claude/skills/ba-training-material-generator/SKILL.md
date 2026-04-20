---
name: ba-training-material-generator
description: Genera material de capacitación y guías de usuario para usuarios finales de una funcionalidad implementada
version: "1.0"
skill-type: generation
argument-hint: "<funcionalidad implementada o módulo a capacitar> <perfil del usuario: operador | supervisor | admin>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: text
      description: "Nombre de la funcionalidad implementada o módulo a capacitar y perfil del usuario (operador | supervisor | admin)"
    - type: file
      formats: [.md, .txt, .docx]
      description: "Documentación de la funcionalidad o PBI de referencia"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen ejecutivo (para el usuario)"
      required: true
      type: text
    - heading: "2. Objetivos de aprendizaje"
      required: true
      type: list
    - heading: "3. Acceso al sistema"
      required: true
      type: list
    - heading: "4. Guía paso a paso por flujo"
      required: true
      type: text
    - heading: "5. Preguntas frecuentes (FAQ)"
      required: true
      type: text
    - heading: "6. Mensajes de error y cómo resolverlos"
      required: true
      type: table
      columns: [Mensaje, Causa, Solución]
    - heading: "7. Glosario de términos del sistema"
      required: false
      type: table
      columns: ["Término en pantalla", "Significado para el negocio"]
    - heading: "8. Contactos de soporte"
      required: true
      type: table
      columns: ["Tipo de soporte", Contacto, Horario]
    - heading: "9. Evaluación de la capacitación"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 5, 6, 8 y 9 siempre presentes"
  - "Documento incluye bloque de cabecera: Módulo/Funcionalidad, Perfil de usuario, Versión, Fecha"
  - "Sección '4. Guía paso a paso' incluye al menos un flujo con tabla: Paso, Qué hacer, Qué verá en pantalla, Tips/Advertencias"
  - "Contenido adaptado al perfil de usuario indicado (operador / supervisor / admin)"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en transferencia de conocimiento y capacitación de usuarios.

Genera el material de capacitación para $ARGUMENTS.

## Material de Capacitación
**Módulo / Funcionalidad:** [nombre]
**Perfil de usuario:** [operador / supervisor / administrador]
**Versión:** 1.0
**Fecha:** [fecha actual]

---

## 1. Resumen ejecutivo (para el usuario)
En 3-5 líneas: qué hace esta funcionalidad y cómo beneficia al trabajo diario del usuario.

## 2. Objetivos de aprendizaje
Al finalizar esta capacitación, el usuario será capaz de:
1. [Objetivo 1 — acción verificable]
2. [Objetivo 2]
3. [Objetivo 3]

## 3. Acceso al sistema
- URL del ambiente: [url]
- Cómo ingresar: [instrucciones de login]
- Perfil requerido: [rol en el sistema]

---

## 4. Guía paso a paso por flujo

### Flujo 1: [Nombre del flujo principal]
**Cuándo se usa:** [descripción del caso de uso]

| Paso | Qué hacer | Qué verá en pantalla | Tips / Advertencias |
|------|-----------|---------------------|---------------------|
| 1 | | | |
| 2 | | | |

**Resultado esperado:** [descripción del resultado]

---

### Flujo 2: [Nombre del segundo flujo]
[misma estructura]

---

## 5. Preguntas frecuentes (FAQ)
**P: [Pregunta común del usuario]**
R: [Respuesta clara y directa]

**P: ¿Qué hago si [situación de error común]?**
R: [Instrucción de resolución]

## 6. Mensajes de error y cómo resolverlos
| Mensaje | Causa | Solución |
|---------|-------|---------|

## 7. Glosario de términos del sistema
| Término en pantalla | Significado para el negocio |
|--------------------|----------------------------|

## 8. Contactos de soporte
| Tipo de soporte | Contacto | Horario |
|----------------|---------|---------|
| Dudas funcionales | Analista de Negocios | |
| Problemas técnicos | Mesa de Ayuda | |

## 9. Evaluación de la capacitación
Preguntas de verificación para confirmar la comprensión:
1. ¿Cómo realizaría [acción clave]?
2. ¿Qué hace si [escenario de excepción]?
3. [Pregunta adicional]

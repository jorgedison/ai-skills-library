---
name: ba-interview-guide-generator
description: Genera guías de entrevista y workshops con preguntas clave por dominio de negocio para levantamiento de requerimientos
version: "1.0"
skill-type: generation
argument-hint: "<dominio o módulo a relevar> <tipo: entrevista-individual | workshop | focus-group>"
allowed-tools: [Read]

input:
  accepts:
    - type: text
      description: "Dominio o módulo a relevar y tipo de sesión (entrevista-individual | workshop | focus-group)"
    - type: file
      formats: [.md, .txt]
      description: "Contexto del dominio o documentación de referencia"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Ficha de la sesión"
      required: true
      type: table
      columns: [Atributo, Detalle]
    - heading: "2. Agenda de la sesión"
      required: true
      type: table
      columns: [Tiempo, Actividad, Responsable]
    - heading: "3. Preguntas por bloque"
      required: true
      type: text
    - heading: "4. Preguntas de profundización (follow-up)"
      required: false
      type: list
    - heading: "5. Artefactos a solicitar al entrevistado"
      required: true
      type: checklist
    - heading: "6. Plantilla de registro de notas"
      required: false
      type: table
      columns: [Pregunta, Respuesta resumida, Requerimiento identificado, Acción siguiente]
    - heading: "7. Criterios de éxito de la sesión"
      required: true
      type: checklist

acceptance-criteria:
  - "Secciones 1, 2, 3, 5 y 7 siempre presentes"
  - "Sección '3. Preguntas por bloque' incluye al menos bloques: AS-IS, Pain points, TO-BE y Reglas de negocio"
  - "Preguntas adaptadas al dominio específico indicado en el input"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en elicitación de requerimientos y facilitación de sesiones.

Genera la guía de entrevista/workshop para $ARGUMENTS.

## 1. Ficha de la sesión
| Atributo | Detalle |
|----------|---------|
| Dominio / Módulo | |
| Tipo de sesión | Entrevista individual / Workshop / Focus group |
| Perfil del entrevistado | |
| Duración estimada | |
| Objetivo principal | |

## 2. Agenda de la sesión
| Tiempo | Actividad | Responsable |
|--------|-----------|-------------|
| 0-5 min | Presentación y contexto | Analista |
| 5-X min | Bloque de preguntas 1 | |
| X-Y min | Bloque de preguntas 2 | |
| Últimos 5 min | Cierre y próximos pasos | Analista |

## 3. Preguntas por bloque

### Bloque 1: Contexto y situación actual (AS-IS)
1. ¿Puede describir cómo realiza actualmente [proceso]?
2. ¿Qué herramientas o sistemas utiliza en este proceso?
3. ¿Cuánto tiempo le toma completar [actividad]?
4. ¿Qué información necesita para iniciar el proceso?
[preguntas adicionales según el dominio específico]

### Bloque 2: Pain points y necesidades
1. ¿Cuáles son los principales problemas o dificultades en el proceso actual?
2. ¿Qué actividades considera que generan mayor demora o reproceso?
3. ¿Ha habido errores frecuentes en este proceso? ¿De qué tipo?
[preguntas adicionales según el dominio específico]

### Bloque 3: Requerimientos y expectativas (TO-BE)
1. ¿Qué esperaría que el nuevo sistema haga diferente?
2. ¿Qué funcionalidad considera imprescindible?
3. ¿Qué reportes o información necesita consultar frecuentemente?
[preguntas adicionales según el dominio específico]

### Bloque 4: Reglas de negocio y restricciones
1. ¿Existen restricciones regulatorias o legales que el proceso debe cumplir?
2. ¿Hay aprobaciones o validaciones obligatorias?
3. ¿Quién tiene autoridad para autorizar [acción clave]?
[preguntas adicionales según el dominio específico]

## 4. Preguntas de profundización (follow-up)
- "¿Puede darme un ejemplo concreto de eso?"
- "¿Con qué frecuencia ocurre esta situación?"
- "¿Quién más está involucrado en esta decisión?"
- "¿Qué pasaría si [escenario excepcional]?"

## 5. Artefactos a solicitar al entrevistado
- [ ] Formularios o plantillas actuales utilizadas
- [ ] Reportes que genera o consume actualmente
- [ ] Documentación de procesos existente
- [ ] Ejemplos de casos de excepción

## 6. Plantilla de registro de notas
| Pregunta | Respuesta resumida | Requerimiento identificado | Acción siguiente |
|----------|-------------------|---------------------------|-----------------|

## 7. Criterios de éxito de la sesión
- [ ] Proceso AS-IS documentado al menos al 80%
- [ ] Al menos 3 pain points identificados y priorizados
- [ ] Expectativas TO-BE capturadas
- [ ] Reglas de negocio críticas identificadas

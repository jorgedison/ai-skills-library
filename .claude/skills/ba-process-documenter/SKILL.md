---
name: ba-process-documenter
description: Estructura y documenta procesos de negocio AS-IS y TO-BE a partir de notas, transcripciones o descripciones informales
version: "1.0"
skill-type: generation
argument-hint: "<notas de reunión, transcripción o descripción informal del proceso>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Notas de reunión, transcripción o descripción informal del proceso"
    - type: text
      description: "Descripción inline del proceso a documentar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Identificación del proceso"
      required: true
      type: list
    - heading: "2. Actores y roles"
      required: true
      type: table
      columns: [Actor, "Tipo (interno/externo)", Responsabilidad en el proceso]
    - heading: "3. Proceso AS-IS (situación actual)"
      required: true
      type: text
    - heading: "4. Entradas y salidas"
      required: true
      type: table
      columns: [Elemento, "Tipo (Input/Output)", Formato, Origen/Destino]
    - heading: "5. Reglas de negocio identificadas"
      required: true
      type: list
    - heading: "6. Pain points detectados"
      required: false
      type: table
      columns: ["#", Descripción del problema, Actor afectado, "Impacto (A/M/B)"]
    - heading: "7. KPIs del proceso"
      required: false
      type: table
      columns: [Métrica, Descripción, Frecuencia de medición]
    - heading: "8. Observaciones y gaps de información"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3, 4 y 5 siempre presentes"
  - "Sección '3. Proceso AS-IS' incluye flujo BPMN en texto: [Inicio] → [Actividad] → <Decisión?>"
  - "Sección '5. Reglas de negocio' usa IDs formato RN-NNN"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en modelado y documentación de procesos.

Estructura y documenta el proceso de negocio descrito en $ARGUMENTS.

## 1. Identificación del proceso
- Nombre oficial del proceso
- Dueño del proceso (Owner)
- Alcance: punto de inicio y punto de fin
- Sistemas involucrados

## 2. Actores y roles
| Actor | Tipo (interno/externo) | Responsabilidad en el proceso |
|-------|----------------------|-------------------------------|

## 3. Proceso AS-IS (situación actual)
Descripción paso a paso en formato numerado:
1. [Paso] — [Actor responsable] — [Sistema/herramienta] — [Output del paso]

### Flujo BPMN en texto
```
[Inicio] → [Actividad 1] → <Decisión?> → [Sí: Actividad 2] → [Fin]
                                        → [No: Actividad 3] → [Fin]
```

## 4. Entradas y salidas
| Elemento | Tipo (Input/Output) | Formato | Origen/Destino |
|----------|--------------------|---------|--------------  |

## 5. Reglas de negocio identificadas
- RN-001: [descripción]
- RN-002: [descripción]

## 6. Pain points detectados
| # | Descripción del problema | Actor afectado | Impacto (A/M/B) |
|---|-------------------------|----------------|-----------------|

## 7. KPIs del proceso
| Métrica | Descripción | Frecuencia de medición |
|---------|-------------|----------------------|

## 8. Observaciones y gaps de información
- Información faltante que requiere validación con stakeholders

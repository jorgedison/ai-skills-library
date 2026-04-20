---
name: sec-threat-modeling-assistant
description: Genera modelo de amenazas STRIDE para una funcionalidad o arquitectura, identificando vectores de ataque y controles
version: "1.0"
skill-type: generation
argument-hint: "<descripción de la funcionalidad o arquitectura a modelar>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Descripción de la funcionalidad, arquitectura o diagrama a modelar"
    - type: text
      description: "Descripción inline de la funcionalidad o componente"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Alcance y Assets"
      required: true
      type: list
    - heading: "2. Actores (Threat Actors)"
      required: true
      type: list
    - heading: "3. Flujo de Datos (DFD)"
      required: true
      type: text
    - heading: "4. Análisis STRIDE por Componente"
      required: true
      type: table
      columns: [Componente, Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation]
    - heading: "5. Amenazas Priorizadas (DREAD simplificado)"
      required: true
      type: table
      columns: [Amenaza, Daño, Reproducibilidad, Explotabilidad, Usuarios Afectados, Detectabilidad, Score]
    - heading: "6. Controles Recomendados por Amenaza"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 al 6 siempre presentes"
  - "Matriz STRIDE en sección 4 cubre todos los componentes identificados en sección 1"
  - "Sección 5 prioriza amenazas con score DREAD"
  - "Output escrito en español con secciones numeradas"
---

Genera un modelo de amenazas usando la metodología STRIDE para la funcionalidad o componente descrito.

**Estructura del Threat Model:**

**1. Alcance y Assets**
- Componentes incluidos en el modelo
- Assets de alto valor (datos, servicios, identidades)

**2. Actores (Threat Actors)**
- Actores externos (usuarios anónimos, atacantes externos)
- Actores internos (usuarios autenticados, empleados)
- Actores privilegiados (admins, sistemas internos)

**3. Flujo de Datos (DFD)**
- Diagrama textual del flujo de datos entre componentes
- Puntos de entrada y salida

**4. Análisis STRIDE por Componente**
| Componente | Spoofing | Tampering | Repudiation | Info Disclosure | DoS | Elevation |
|---|---|---|---|---|---|---|

**5. Amenazas Priorizadas (DREAD simplificado)**
| Amenaza | Daño | Reproducibilidad | Explotabilidad | Usuarios Afectados | Detectabilidad | Score |
|---|---|---|---|---|---|---|

**6. Controles Recomendados por Amenaza**

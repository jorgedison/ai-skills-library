---
name: ba-pbi-dependency-mapper
description: Identifica dependencias funcionales y técnicas entre PBIs y determina el orden óptimo de desarrollo
version: "1.0"
skill-type: analysis
argument-hint: "<lista de PBIs o descripción de las funcionalidades del sprint/release>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx, .csv]
      description: "Lista de PBIs o descripción de funcionalidades del sprint/release"
    - type: text
      description: "Lista de PBIs con descripción inline"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de PBIs analizados"
      required: true
      type: table
      columns: [PBI, Título, Descripción resumida]
    - heading: "2. Tipos de dependencias identificadas"
      required: true
      type: text
    - heading: "3. Grafo de dependencias"
      required: true
      type: text
    - heading: "4. Orden óptimo de desarrollo"
      required: true
      type: table
      columns: [Orden, PBI, Justificación, PBIs que desbloquea]
    - heading: "5. PBIs críticos (bloquean a muchos otros)"
      required: true
      type: table
      columns: [PBI, Cantidad de dependientes, Riesgo de retraso]
    - heading: "6. PBIs independientes (paralelizables)"
      required: false
      type: list
    - heading: "7. Riesgos de dependencias"
      required: false
      type: table
      columns: [Riesgo, PBIs afectados, Probabilidad, Impacto, Mitigación]
    - heading: "8. Recomendación de distribución por sprint"
      required: true
      type: table
      columns: [Sprint, PBIs recomendados, Lógica de agrupación]

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 5 y 8 siempre presentes"
  - "Sección '3. Grafo de dependencias' usa notación textual: PBI-XXX ──requiere──► PBI-YYY"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en análisis de dependencias y planificación de releases.

Mapea las dependencias entre los PBIs descritos en $ARGUMENTS.

## 1. Inventario de PBIs analizados
| PBI | Título | Descripción resumida |
|-----|--------|---------------------|

## 2. Tipos de dependencias identificadas

### Dependencias funcionales (negocio)
Un PBI no puede demostrarse/usarse sin que otro esté completo.
| PBI dependiente | Depende de | Tipo | Descripción de la dependencia |
|----------------|-----------|------|-------------------------------|
| PBI-XXX | PBI-YYY | Funcional | [explicación] |

### Dependencias técnicas (datos/servicios)
Un PBI necesita datos, APIs o infraestructura que provee otro.
| PBI dependiente | Depende de | Tipo | Descripción |
|----------------|-----------|------|-------------|

### Dependencias de UI/UX
Un PBI reutiliza componentes o flujos definidos en otro.
| PBI dependiente | Depende de | Componente compartido |
|----------------|-----------|----------------------|

## 3. Grafo de dependencias
```
[PBI-001: Nombre]
    ├──► [PBI-003: Nombre] (bloquea)
    └──► [PBI-005: Nombre] (bloquea)

[PBI-002: Nombre] (independiente)

[PBI-004: Nombre]
    └──► [PBI-001: Nombre] (bloquea)
```

## 4. Orden óptimo de desarrollo
| Orden | PBI | Justificación | PBIs que desbloquea |
|-------|-----|--------------|---------------------|
| 1 | | | |
| 2 | | | |

## 5. PBIs críticos (bloquean a muchos otros)
| PBI | Cantidad de dependientes | Riesgo de retraso |
|-----|------------------------|------------------|

## 6. PBIs independientes (paralelizables)
PBIs que pueden desarrollarse en paralelo sin riesgo:
- PBI-XXX, PBI-YYY, PBI-ZZZ

## 7. Riesgos de dependencias
| Riesgo | PBIs afectados | Probabilidad | Impacto | Mitigación |
|--------|---------------|-------------|---------|-----------|

## 8. Recomendación de distribución por sprint
| Sprint | PBIs recomendados | Lógica de agrupación |
|--------|------------------|---------------------|

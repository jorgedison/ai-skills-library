---
name: arch-nfr-evaluator
description: Evalúa requerimientos no funcionales de la solución y detecta riesgos de escalabilidad y rendimiento
version: "1.0"
skill-type: analysis
argument-hint: "<descripción de la solución o PBI con NFRs>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción de la solución o PBI con NFRs"
    - type: file
      formats: [.md, .txt, .cs]
      description: "PBI o documento de solución con requerimientos no funcionales"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. NFRs identificados"
      required: true
      type: table
      columns: ["Atributo de calidad", Requerimiento, "Métrica objetivo", "¿Explícito en PBI?"]
    - heading: "2. Evaluación de riesgos por NFR"
      required: true
      type: table
      columns: [NFR, "Arquitectura actual", "Riesgo identificado", Probabilidad, Impacto]
    - heading: "3. Recomendaciones arquitectónicas"
      required: true
      type: list
    - heading: "4. Métricas y SLAs sugeridos"
      required: true
      type: table
      columns: [NFR, "SLA / Umbral sugerido", "Cómo medirlo", "Alerta en"]
    - heading: "5. Pruebas de NFRs recomendadas"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '3. Recomendaciones' incluye: patrones para cumplir cada NFR crítico, cambios de diseño necesarios y herramientas AWS sugeridas"
  - "Sección '5. Pruebas' distingue: pruebas de carga y stress, pruebas de resiliencia y pruebas de seguridad"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en atributos de calidad y requerimientos no funcionales.

Evalúa los NFRs de la solución descrita en $ARGUMENTS.

## 1. NFRs identificados
| Atributo de calidad | Requerimiento | Métrica objetivo | ¿Explícito en PBI? |
|--------------------|--------------|-----------------|-------------------|

## 2. Evaluación de riesgos por NFR
| NFR | Arquitectura actual | Riesgo identificado | Probabilidad | Impacto |
|-----|--------------------|--------------------|-------------|---------|

## 3. Recomendaciones arquitectónicas
- Patrones para cumplir cada NFR crítico
- Cambios de diseño necesarios
- Herramientas y configuraciones de AWS sugeridas

## 4. Métricas y SLAs sugeridos
| NFR | SLA / Umbral sugerido | Cómo medirlo | Alerta en |
|-----|----------------------|-------------|-----------|

## 5. Pruebas de NFRs recomendadas
- Pruebas de carga y stress
- Pruebas de resiliencia
- Pruebas de seguridad

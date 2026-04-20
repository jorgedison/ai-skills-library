---
name: ba-business-rules-extractor
description: Identifica y estructura reglas de negocio implícitas y explícitas en documentación de procesos o requerimientos
version: "1.0"
skill-type: analysis
argument-hint: "<documentación de proceso, BRD, notas de reunión o descripción del dominio>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Documento de proceso, BRD, notas de reunión o descripción del dominio"
    - type: text
      description: "Descripción inline del dominio o proceso"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen de extracción"
      required: true
      type: text
    - heading: "2. Catálogo de reglas de negocio"
      required: true
      type: text
    - heading: "3. Matriz de decisión (si aplica)"
      required: false
      type: table
    - heading: "4. Reglas con ambigüedad o conflicto"
      required: true
      type: table
      columns: [ID Regla, Ambigüedad detectada, Pregunta a validar con el negocio]
    - heading: "5. Reglas implícitas inferidas"
      required: false
      type: table
      columns: [ID, Regla inferida, Evidencia de inferencia, Prioridad de validación]
    - heading: "6. Impacto en el sistema"
      required: false
      type: text
    - heading: "7. Próximos pasos"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 4 y 7 siempre presentes"
  - "Catálogo en sección 2 clasifica reglas por tipo: validación | cálculo | autorización | flujo | regulatoria"
  - "IDs de reglas siguen formato RN-TIPO-NNN (ej. RN-VAL-001)"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en extracción y catalogación de reglas de negocio.

Analiza el documento en $ARGUMENTS y extrae el catálogo completo de reglas de negocio.

## 1. Resumen de extracción
- Total de reglas identificadas: X
- Reglas explícitas (documentadas): X
- Reglas implícitas (inferidas): X
- Reglas con ambigüedad que requieren validación: X

## 2. Catálogo de reglas de negocio

### Reglas de validación
| ID | Regla | Tipo | Fuente | Estado |
|----|-------|------|--------|--------|
| RN-VAL-001 | | Explícita/Implícita | [sección del doc] | Confirmada/Por validar |

### Reglas de cálculo
| ID | Regla | Fórmula/Lógica | Fuente | Estado |
|----|-------|----------------|--------|--------|
| RN-CALC-001 | | | | |

### Reglas de autorización y aprobación
| ID | Regla | Rol autorizador | Condición | Fuente | Estado |
|----|-------|----------------|-----------|--------|--------|
| RN-AUTH-001 | | | | | |

### Reglas de flujo y transición
| ID | Regla | Condición de entrada | Resultado | Fuente | Estado |
|----|-------|---------------------|-----------|--------|--------|
| RN-FLOW-001 | | | | | |

### Reglas regulatorias / legales
| ID | Regla | Marco regulatorio | Fuente | Estado |
|----|-------|-------------------|--------|--------|
| RN-REG-001 | | | | |

## 3. Matriz de decisión (si aplica)
| Condición 1 | Condición 2 | Condición N | Acción resultante |
|-------------|-------------|-------------|-------------------|

## 4. Reglas con ambigüedad o conflicto
| ID Regla | Ambigüedad detectada | Pregunta a validar con el negocio |
|----------|---------------------|----------------------------------|

## 5. Reglas implícitas inferidas
Reglas no documentadas explícitamente pero deducibles del contexto:
| ID | Regla inferida | Evidencia de inferencia | Prioridad de validación |
|----|---------------|------------------------|------------------------|

## 6. Impacto en el sistema
Para cada regla crítica, indicar:
- ¿Requiere configuración en BD? Sí/No
- ¿Requiere validación en UI? Sí/No
- ¿Requiere validación en backend? Sí/No
- ¿Es configurable por la autoridad? Sí/No

## 7. Próximos pasos
- Reglas que deben ser validadas con el PO/stakeholder antes del sprint
- Reglas que impactan el modelo de datos

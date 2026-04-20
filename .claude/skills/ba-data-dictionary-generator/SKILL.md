---
name: ba-data-dictionary-generator
description: Genera diccionario de datos de negocio con definiciones, reglas de validación y mapeo entre sistemas a partir de requerimientos
version: "1.0"
skill-type: generation
argument-hint: "<descripción del módulo, requerimientos funcionales o modelo de datos del dominio>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .docx]
      description: "Descripción del módulo, requerimientos funcionales o modelo de datos"
    - type: text
      description: "Descripción inline del dominio de datos"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Glosario de términos de negocio"
      required: true
      type: table
      columns: [Término, Definición de negocio, Sinónimos, Área dueña]
    - heading: "2. Catálogo de entidades de negocio"
      required: true
      type: text
    - heading: "3. Catálogo de códigos y valores de dominio"
      required: false
      type: table
      columns: [Código, Descripción, Valores permitidos]
    - heading: "4. Reglas de calidad de datos"
      required: true
      type: table
      columns: [ID, Atributo, Regla, Severidad si se viola]
    - heading: "5. Mapeo entre sistemas"
      required: false
      type: table
      columns: [Atributo negocio, Sistema origen, Campo origen, Sistema destino, Campo destino, Transformación]
    - heading: "6. Datos sensibles y clasificación"
      required: true
      type: table
      columns: [Entidad/Atributo, Clasificación, Marco regulatorio, Control requerido]
    - heading: "7. Historial de cambios"
      required: false
      type: table
      columns: [Versión, Fecha, Atributo modificado, Cambio]

acceptance-criteria:
  - "Secciones 1, 2, 4 y 6 siempre presentes"
  - "Clasificación en sección 6 usa: Público | Interno | Confidencial | Restringido"
  - "Cada entidad en sección 2 incluye tabla de atributos con tipo, obligatoriedad y reglas de validación"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Negocios senior especializado en gobierno de datos y documentación funcional.

Genera el diccionario de datos de negocio para $ARGUMENTS.

## Diccionario de Datos de Negocio
**Módulo:** [nombre]
**Versión:** 1.0
**Fecha:** [fecha actual]

---

## 1. Glosario de términos de negocio
| Término | Definición de negocio | Sinónimos | Área dueña |
|---------|----------------------|-----------|-----------|

---

## 2. Catálogo de entidades de negocio

Para cada entidad:

### Entidad: [Nombre de la entidad]
**Descripción de negocio:** Qué representa esta entidad en términos de negocio
**Alias:** Otros nombres usados en el negocio
**Dueño de datos:** Área/rol responsable

| Atributo | Descripción de negocio | Tipo | Obligatorio | Reglas de validación | Valores permitidos | Ejemplo |
|----------|----------------------|------|-------------|---------------------|-------------------|---------|
| [nombre] | | Texto/Número/Fecha/Booleano | Sí/No | | | |

**Relaciones con otras entidades:**
- [Entidad A] → [tipo de relación] → [Entidad B]

---

## 3. Catálogo de códigos y valores de dominio
| Código | Descripción | Valores permitidos |
|--------|-------------|-------------------|

## 4. Reglas de calidad de datos
| ID | Atributo | Regla | Severidad si se viola |
|----|----------|-------|----------------------|
| RCD-001 | | | Error / Advertencia |

## 5. Mapeo entre sistemas
| Atributo (negocio) | Sistema origen | Campo origen | Sistema destino | Campo destino | Transformación |
|--------------------|---------------|--------------|----------------|--------------|----------------|

## 6. Datos sensibles y clasificación
| Entidad / Atributo | Clasificación | Marco regulatorio | Control requerido |
|--------------------|--------------|-------------------|------------------|
| | Público / Interno / Confidencial / Restringido | GDPR / ISO 27001 | |

## 7. Historial de cambios
| Versión | Fecha | Atributo modificado | Cambio |
|---------|-------|---------------------|--------|

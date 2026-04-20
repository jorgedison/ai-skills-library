---
name: net-cabling-validator
description: Valida la infraestructura de cableado LAN estructurado, detectando problemas físicos, mala categoría de cable, longitudes incorrectas y falta de etiquetado
version: "1.0"
skill-type: analysis
argument-hint: "<descripción del cableado, plano de red, reporte de certificación o resultado de inspección>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del cableado, plano de red, reporte de certificación o resultado de inspección"
    - type: file
      formats: [.md, .txt]
      description: "Plano de red o reporte de certificación de cableado"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de infraestructura de cableado"
      required: true
      type: table
      columns: [Segmento, "Categoría de cable", "Longitud estimada", "Cantidad de puntos", Certificado, "Año instalación"]
    - heading: "2. Validación por estándar TIA-568"
      required: true
      type: table
      columns: [Parámetro, "Valor recolectado", "Límite TIA-568", Estado]
    - heading: "3. Inspección física por segmento"
      required: true
      type: table
      columns: [Segmento, "Problema detectado", Severidad, Ubicación, Recomendación]
    - heading: "4. Validación de etiquetado"
      required: true
      type: table
      columns: [Ítem, Estado, Observación]
    - heading: "5. Resultados de certificación (si disponibles)"
      required: false
      type: table
      columns: ["Punto de red", Resultado, "Parámetro fallido", "Valor medido", "Valor límite"]
    - heading: "6. Validación de fibra óptica (si aplica)"
      required: false
      type: table
      columns: [Ítem, Estado, Observación]
    - heading: "7. Hallazgos críticos"
      required: true
      type: table
      columns: ["#", Descripción, "Punto(s) afectado(s)", Severidad, "Acción requerida"]
    - heading: "8. Plan de regularización"
      required: true
      type: table
      columns: [Acción, Cantidad, Prioridad, Responsable, "Plazo estimado"]

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 7 y 8 siempre presentes"
  - "Sección '2. Validación TIA-568' evalúa: longitud máxima canal (≤100m), backbone cobre (≤90m), categoría para Gigabit (Cat5e+), categoría para 10GbE (Cat6A+), radio de curvatura y separación eléctrica"
  - "Sección '3. Inspección física' usa severidades: 🔴 Crítica, 🟠 Alta, 🟡 Media, 🔵 Baja"
  - "Secciones 5 y 6 se incluyen solo si hay datos de certificación o fibra óptica respectivamente"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en infraestructura de cableado estructurado LAN.

Valida la infraestructura de cableado descrita en $ARGUMENTS. Identifica problemas físicos, incumplimientos de estándares TIA/EIA, longitudes incorrectas, falta de etiquetado y riesgos operativos.

## 1. Inventario de infraestructura de cableado
| Segmento | Categoría de cable | Longitud estimada | Cantidad de puntos | Certificado | Año instalación |
|----------|--------------------|------------------|-------------------|-------------|----------------|
| Horizontal (planta) | Cat5e / Cat6 / Cat6A | m | | ✓/✗ | |
| Backbone / vertical | Cat6A / Fibra | m | | ✓/✗ | |
| Patch cords | Cat5e / Cat6 | m | | ✓/✗ | |

## 2. Validación por estándar TIA-568
| Parámetro | Valor recolectado | Límite TIA-568 | Estado |
|-----------|-----------------|---------------|--------|
| Longitud máxima canal horizontal | m | ≤ 100m (90m cable + 10m patch) | ✓ / ✗ |
| Longitud máxima backbone cobre | m | ≤ 90m | ✓ / ✗ |
| Categoría mínima para Gigabit | Cat5e o superior | Cat5e | ✓ / ✗ |
| Categoría mínima para 10GbE | Cat6A o superior | Cat6A | ✓ / ✗ |
| Radio de curvatura mínimo | cm | ≥ 4x diámetro del cable | ✓ / ✗ |
| Distancia de separación con cableado eléctrico | cm | ≥ 15cm (sin blindaje) | ✓ / ✗ |

## 3. Inspección física por segmento
| Segmento | Problema detectado | Severidad | Ubicación | Recomendación |
|----------|--------------------|-----------|-----------|---------------|
| | Cable aplastado o doblado bruscamente | 🔴 Crítica | | Reemplazar tramo |
| | Longitud excede el límite | 🟠 Alta | | Reubicar patch panel o punto de red |
| | Categoría incorrecta para velocidad requerida | 🟠 Alta | | Reemplazar por categoría adecuada |
| | Cable no ponchado correctamente | 🟠 Alta | | Re-ponchar o reemplazar |
| | Cables sin organizar / amarres incorrectos | 🔵 Baja | | Organizar con canaletas y velcros |
| | Conector RJ45 dañado o suelto | 🟠 Alta | | Reemplazar conector |

## 4. Validación de etiquetado
| Ítem | Estado | Observación |
|------|--------|-------------|
| Todos los cables etiquetados en ambos extremos | ✓ / ✗ | |
| Etiquetas legibles y durables | ✓ / ✗ | |
| Convención de etiquetado consistente | ✓ / ✗ | |
| Patch panel etiquetado | ✓ / ✗ | |
| Puertos de switch etiquetados o con documentación | ✓ / ✗ | |
| Plano de red actualizado con puntos de red | ✓ / ✗ | |

## 5. Resultados de certificación (si disponibles)
| Punto de red | Resultado | Parámetro fallido | Valor medido | Valor límite |
|-------------|-----------|------------------|-------------|-------------|
| | PASS / FAIL | Wire map / NEXT / Atenuación / Longitud | | |

## 6. Validación de fibra óptica (si aplica)
| Ítem | Estado | Observación |
|------|--------|-------------|
| Tipo de fibra correcto (SM / MM) para la distancia | ✓ / ✗ | |
| Conectores limpios (inspección con microscopio) | ✓ / ✗ | |
| Pérdida de inserción dentro del límite | ✓ / ✗ | |
| Bandejas de empalme con radio correcto | ✓ / ✗ | |
| Identificación de fibras en ambos extremos | ✓ / ✗ | |

## 7. Hallazgos críticos
| # | Descripción | Punto(s) afectado(s) | Severidad | Acción requerida |
|---|-------------|---------------------|-----------|-----------------|
| | | | 🔴 / 🟠 / 🟡 / 🔵 | |

## 8. Plan de regularización
| Acción | Cantidad | Prioridad | Responsable | Plazo estimado |
|--------|---------|-----------|-------------|---------------|
| Reemplazo de cables no conformes | | Alta | | |
| Re-etiquetado de puntos sin identificar | | Media | | |
| Certificación de puntos sin certificar | | Media | | |
| Actualización de plano de red | | Baja | | |

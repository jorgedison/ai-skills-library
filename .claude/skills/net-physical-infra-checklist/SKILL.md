---
name: net-physical-infra-checklist
description: Genera checklist de validación de infraestructura física de red (UPS, temperatura, rack, energía) para sitios de telecomunicaciones y data centers
version: "1.0"
skill-type: generation
argument-hint: "<descripción del sitio, inventario de equipos o resultado de inspección física>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del sitio, inventario de equipos o resultado de inspección física"
    - type: file
      formats: [.md, .txt]
      description: "Inventario de equipos o reporte de inspección del sitio"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Información del sitio"
      required: true
      type: table
      columns: [Campo, Valor]
    - heading: "2. Validación de UPS y energía"
      required: true
      type: table
    - heading: "3. Validación de temperatura y refrigeración"
      required: true
      type: table
      columns: [Ítem, "Valor medido", "Umbral aceptable", Estado]
    - heading: "4. Validación de rack y montaje"
      required: true
      type: table
      columns: [Ítem, Estado, Observación]
    - heading: "5. Validación de seguridad física"
      required: true
      type: table
      columns: [Ítem, Estado, Observación]
    - heading: "6. Estado general de equipos"
      required: true
      type: table
      columns: [Equipo, Modelo, "Estado visual", "Temperatura interna", "Alertas LED", Observación]
    - heading: "7. Hallazgos y riesgos identificados"
      required: true
      type: table
      columns: ["#", Descripción, Severidad, "Acción requerida", Plazo]
    - heading: "8. Evidencia fotográfica requerida"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 8 siempre presentes"
  - "Sección '2. Validación de UPS y energía' incluye 2 sub-secciones: 'UPS' (con umbrales: batería >80%, autonomía >30min, carga <80%) y 'Energía comercial y respaldo'"
  - "Sección '3. Temperatura' evalúa umbrales: temperatura ambiente 18–27°C, frente de rack <25°C, parte trasera <35°C, humedad 40–60%"
  - "Sección '7. Hallazgos' usa severidades 🔴 Crítica / 🟠 Alta / 🟡 Media / 🔵 Baja y plazos: Inmediato / 7 días / 30 días"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en infraestructura física de telecomunicaciones y data centers.

Genera un checklist completo de validación de infraestructura física para el sitio descrito en $ARGUMENTS. Evalúa condiciones de energía, refrigeración, seguridad física y estado de equipos.

## 1. Información del sitio
| Campo | Valor |
|-------|-------|
| Nombre del sitio | |
| Tipo de instalación | Data center / Sala de servidores / Rack de piso / Gabinete remoto |
| Fecha de inspección | |
| Técnico responsable | |
| Equipos críticos presentes | |

## 2. Validación de UPS y energía

### UPS
| Ítem | Estado | Valor medido | Umbral | Observación |
|------|--------|-------------|--------|-------------|
| Estado general del UPS | OK / Alarma / Falla | | | |
| Nivel de batería | % | | > 80% | |
| Autonomía estimada | min | | > 30 min | |
| Fecha último reemplazo de batería | | | < 3 años | |
| Carga actual del UPS | % | | < 80% | |
| Voltaje de entrada | V | | 220V ±10% | |
| Voltaje de salida | V | | 220V ±5% | |
| Alarmas activas | Sí/No | | Ninguna | |
| Última prueba de descarga documentada | Fecha | | < 6 meses | |

### Energía comercial y respaldo
| Ítem | Estado | Observación |
|------|--------|-------------|
| Circuitos dedicados para equipos de red | ✓ / ✗ | |
| PDU instalada en rack | ✓ / ✗ | |
| Generador disponible en sitio | ✓ / ✗ | |
| Tiempo de arranque del generador | min | |
| ATS (Automatic Transfer Switch) instalado | ✓ / ✗ | |
| Puesta a tierra verificada | ✓ / ✗ | |

## 3. Validación de temperatura y refrigeración
| Ítem | Valor medido | Umbral aceptable | Estado |
|------|-------------|-----------------|--------|
| Temperatura ambiente sala | °C | 18°C – 27°C | |
| Temperatura frente de rack | °C | < 25°C | |
| Temperatura parte trasera de rack | °C | < 35°C | |
| Humedad relativa | % | 40% – 60% | |
| Aire acondicionado operativo | Sí/No | | |
| Flujo de aire correcto (frío-caliente) | ✓ / ✗ | | |
| Blanking panels instalados en espacios vacíos | ✓ / ✗ | | |

## 4. Validación de rack y montaje
| Ítem | Estado | Observación |
|------|--------|-------------|
| Rack asegurado al piso / pared | ✓ / ✗ | |
| Equipos montados con tornillos correctos | ✓ / ✗ | |
| Cables organizados con bandejas y velcros | ✓ / ✗ | |
| Etiquetado de equipos legible | ✓ / ✗ | |
| Espacio libre para disipación de calor | ✓ / ✗ | |
| Capacidad del rack | U disponibles / U totales | |
| Puerta del rack con cerradura funcional | ✓ / ✗ | |

## 5. Validación de seguridad física
| Ítem | Estado | Observación |
|------|--------|-------------|
| Acceso al rack restringido | ✓ / ✗ | |
| Registro de acceso físico (bitácora / lector) | ✓ / ✗ | |
| Cámara de seguridad en sala | ✓ / ✗ | |
| Sistema de detección de incendio | ✓ / ✗ | |
| Extintor adecuado (CO2 / agente limpio) | ✓ / ✗ | |
| Señalización de emergencia visible | ✓ / ✗ | |

## 6. Estado general de equipos
| Equipo | Modelo | Estado visual | Temperatura interna | Alertas LED | Observación |
|--------|--------|--------------|--------------------|-----------  |-------------|

## 7. Hallazgos y riesgos identificados
| # | Descripción | Severidad | Acción requerida | Plazo |
|---|-------------|-----------|-----------------|-------|
| | | 🔴 Crítica / 🟠 Alta / 🟡 Media / 🔵 Baja | | Inmediato / 7 días / 30 días |

## 8. Evidencia fotográfica requerida
- Estado general del rack (frente y posterior)
- Display del UPS con nivel de batería y carga
- Termómetro mostrando temperatura ambiente
- Estado de cableado y organización
- Cualquier alarma o condición anormal visible

---
name: net-failover-test-planner
description: Genera plan de pruebas de failover y redundancia para enlaces de telecomunicaciones, equipos de red y servicios críticos
version: "1.0"
skill-type: generation
argument-hint: "<diagrama de red, descripción de enlaces redundantes o inventario de equipos>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Diagrama de red, descripción de enlaces redundantes o inventario de equipos"
    - type: file
      formats: [.md, .txt]
      description: "Diagrama de red o documentación de redundancia"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de componentes redundantes"
      required: true
      type: table
      columns: [Componente, Primario, "Secundario / Respaldo", "Tipo de failover", "Tiempo de conmutación esperado"]
    - heading: "2. Plan de pruebas de failover"
      required: true
      type: table
    - heading: "3. Matriz de resultados"
      required: true
      type: table
      columns: [Prueba, "Fecha ejecución", Resultado, "Tiempo de failover real", Observaciones, "¿Aprobada?"]
    - heading: "4. Riesgos del plan de pruebas"
      required: true
      type: table
      columns: [Riesgo, Probabilidad, Impacto, Mitigación]
    - heading: "5. Cronograma de pruebas sugerido"
      required: true
      type: table
      columns: [Prueba, "Frecuencia recomendada", "Próxima ejecución"]
    - heading: "6. Evidencia requerida"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 6 siempre presentes"
  - "Sección '2. Plan de pruebas' incluye 4 sub-secciones: Prueba 1 (Failover enlace WAN), Prueba 2 (Failover router/gateway), Prueba 3 (Failover energía/UPS), Prueba 4 (Failover switch core); cada una como tabla Campo/Detalle"
  - "Cada prueba incluye: Objetivo, Procedimiento paso a paso, Criterio de éxito y Criterio de fracaso (al menos Prueba 1)"
  - "Sección '5. Cronograma' incluye frecuencias: WAN y gateway semestral, energía y switch anual"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en alta disponibilidad y pruebas de continuidad de red.

Genera un plan completo de pruebas de failover y redundancia para el entorno descrito en $ARGUMENTS. El plan debe ser ejecutable con ventanas de mantenimiento definidas y criterios de éxito/fracaso claros.

## 1. Inventario de componentes redundantes
| Componente | Primario | Secundario / Respaldo | Tipo de failover | Tiempo de conmutación esperado |
|------------|---------|----------------------|-----------------|-------------------------------|
| Enlace WAN | | | Automático / Manual | |
| Router | | | HSRP / VRRP / Manual | |
| Switch core | | | STP / Stack / Manual | |
| Firewall | | | Active-Passive / Active-Active | |
| Energía (UPS / generador) | | | Automático | |

## 2. Plan de pruebas de failover

### Prueba 1 — Failover de enlace WAN principal
| Campo | Detalle |
|-------|---------|
| Objetivo | Verificar que el enlace secundario toma el tráfico al caer el primario |
| Ventana sugerida | Horario de bajo impacto (ej. sábado 02:00–04:00) |
| Prerrequisitos | Enlace secundario activo y validado, monitoreo habilitado |
| Procedimiento | 1. Registrar estado baseline (rutas, latencia, tráfico) |
| | 2. Desconectar físicamente o bajar interfaz del enlace primario |
| | 3. Medir tiempo hasta que el tráfico migra al secundario |
| | 4. Validar conectividad completa por el enlace secundario |
| | 5. Restaurar enlace primario y verificar reconvergencia |
| Criterio de éxito | Failover < [tiempo configurado], sin pérdida de sesiones críticas |
| Criterio de fracaso | Failover no ocurre, tiempo > umbral o servicios críticos caen |
| Rollback | Reconexión del enlace primario |

### Prueba 2 — Failover de router / gateway principal
| Campo | Detalle |
|-------|---------|
| Objetivo | Verificar que el protocolo de redundancia (HSRP/VRRP) funciona correctamente |
| Procedimiento | 1. Identificar router activo (master) |
| | 2. Apagar o simular falla del router activo |
| | 3. Verificar tiempo de conmutación al standby |
| | 4. Validar que los hosts mantienen conectividad sin reconfiguración |
| Criterio de éxito | Conmutación < 5 segundos, IP virtual responde desde standby |

### Prueba 3 — Failover de energía (UPS)
| Campo | Detalle |
|-------|---------|
| Objetivo | Verificar autonomía del UPS y comportamiento de equipos ante corte de energía |
| Procedimiento | 1. Registrar carga actual del UPS |
| | 2. Cortar energía comercial (abrir breaker) |
| | 3. Verificar que todos los equipos críticos continúan operando |
| | 4. Medir tiempo real de autonomía vs. tiempo declarado |
| | 5. Restaurar energía y verificar que no hubo pérdida de datos |
| Criterio de éxito | Todos los equipos críticos operativos durante la autonomía declarada |

### Prueba 4 — Failover de switch core
| Campo | Detalle |
|-------|---------|
| Objetivo | Verificar redundancia de switch core o convergencia STP ante falla |
| Procedimiento | 1. Identificar puertos redundantes activos |
| | 2. Desconectar enlace uplink primario del switch core |
| | 3. Medir tiempo de convergencia STP / reconexión de stack |
| | 4. Validar que el tráfico fluye por el enlace alternativo |
| Criterio de éxito | Convergencia < 30 segundos (RSTP), sin bucles detectados |

## 3. Matriz de resultados
| Prueba | Fecha ejecución | Resultado | Tiempo de failover real | Observaciones | ¿Aprobada? |
|--------|----------------|-----------|------------------------|---------------|-----------|

## 4. Riesgos del plan de pruebas
| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|-------------|---------|------------|
| Failover no automático — requiere intervención manual | | | Tener técnico en sitio |
| Servicios críticos interrumpidos durante prueba | | | Ejecutar en ventana de mantenimiento |
| Failback no funciona correctamente | | | Validar procedimiento de rollback antes |

## 5. Cronograma de pruebas sugerido
| Prueba | Frecuencia recomendada | Próxima ejecución |
|--------|----------------------|------------------|
| Failover WAN | Semestral | |
| Failover de gateway | Semestral | |
| Failover de energía | Anual | |
| Failover de switch | Anual | |

## 6. Evidencia requerida
- Capturas de tráfico antes, durante y después del failover
- Logs de equipos con timestamps
- Tiempo de failover medido con herramienta (ping continuo / monitoreo)
- Firmas del técnico responsable y del representante del cliente

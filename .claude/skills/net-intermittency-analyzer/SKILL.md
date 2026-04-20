---
name: net-intermittency-analyzer
description: Analiza problemas de intermitencia en la red, correlaciona síntomas con causas probables y genera estrategia de diagnóstico con retries, timeouts y manejo de reconexiones
version: "1.0"
skill-type: analysis
argument-hint: "<descripción de síntomas, logs de red, reportes de usuarios o capturas de tráfico>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción de síntomas, logs de red, reportes de usuarios o capturas de tráfico"
    - type: file
      formats: [.md, .txt]
      description: "Logs de red o reporte de síntomas de intermitencia"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Caracterización del problema"
      required: true
      type: table
      columns: [Campo, Descripción]
    - heading: "2. Árbol de diagnóstico diferencial"
      required: true
      type: text
    - heading: "3. Causas probables por patrón"
      required: true
      type: table
    - heading: "4. Plan de captura de evidencia"
      required: true
      type: table
      columns: [Paso, Herramienta, "Qué capturar", Duración]
    - heading: "5. Análisis de logs"
      required: true
      type: text
    - heading: "6. Recomendaciones de resiliencia para aplicaciones"
      required: true
      type: table
    - heading: "7. Hallazgos y causa raíz identificada"
      required: true
      type: table
      columns: ["#", "Causa raíz", Evidencia, Severidad, Solución]
    - heading: "8. Cronograma de resolución"
      required: true
      type: table
      columns: [Acción, Responsable, Plazo, Estado]

acceptance-criteria:
  - "Secciones 1 a 8 siempre presentes"
  - "Sección '2. Árbol' incluye diagrama ASCII en bloque de código mostrando árbol de decisión desde síntoma hasta causa"
  - "Sección '3. Causas probables' incluye 3 sub-secciones por patrón: hora pico, aleatoria y nocturna; cada una como tabla Causa/Probabilidad/Cómo confirmar"
  - "Sección '5. Análisis de logs' incluye bloque de código con indicadores Cisco/IOS a buscar (interface up/down, STP topology change, DHCP conflict, alta CPU)"
  - "Sección '6. Resiliencia' incluye: tabla de timeouts recomendados, recomendaciones de retry con backoff exponencial y circuit breaker, y tabla de configuración de reconexión automática"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en diagnóstico de problemas intermitentes de red empresarial.

Analiza el problema de intermitencia descrito en $ARGUMENTS. Los problemas intermitentes son los más difíciles de diagnosticar — genera un plan estructurado de captura de evidencia, correlación de causas y recomendaciones de resiliencia para las aplicaciones afectadas.

## 1. Caracterización del problema
| Campo | Descripción |
|-------|-------------|
| Síntoma reportado | |
| Frecuencia de ocurrencia | Varias veces al día / Diario / Semanal / Aleatorio |
| Duración de cada episodio | Segundos / Minutos / Variable |
| Hora de ocurrencia | Hora pico / Aleatoria / Noche |
| Usuarios / sistemas afectados | |
| Servicios afectados | |
| ¿Afecta a todos los usuarios simultáneamente? | Sí / No (si No: problema de endpoint, no de red) |
| ¿Se recupera solo o requiere intervención? | Solo / Requiere reinicio de equipo / Requiere intervención ISP |

## 2. Árbol de diagnóstico diferencial

```
[Síntoma: intermitencia]
    │
    ├─► ¿Afecta a TODOS los usuarios simultáneamente?
    │       │
    │       ├─ NO ──► Problema en endpoint específico (NIC, driver, cable de puesto)
    │       │
    │       └─ SÍ ──► ¿Se pierde el gateway LAN?
    │                   │
    │                   ├─ SÍ ──► Problema en red LAN (switch, cable troncal, loop STP)
    │                   │
    │                   └─ NO ──► ¿Se pierde solo internet / servicios externos?
    │                               │
    │                               ├─ SÍ ──► Problema en enlace WAN o en el ISP
    │                               │
    │                               └─ NO ──► Problema en servicio específico (DNS, app, servidor)
```

## 3. Causas probables por patrón

### Patrón: Intermitencia en hora pico (09:00–11:00 / 14:00–16:00)
| Causa probable | Probabilidad | Cómo confirmar |
|----------------|-------------|----------------|
| Saturación de ancho de banda WAN | Alta | Verificar utilización del enlace en esa hora |
| Sobrecarga del switch core / router | Media | Revisar CPU y memoria del equipo durante el evento |
| Saturación de DHCP pool | Baja | Revisar cantidad de leases activos vs. rango configurado |

### Patrón: Intermitencia aleatoria sin correlación horaria
| Causa probable | Probabilidad | Cómo confirmar |
|----------------|-------------|----------------|
| Problemas de cableado físico (cable dañado, conector flojo) | Alta | Certificar cable, revisar errores de interfaz |
| Interferencia en enlace inalámbrico (si es radio/microonda) | Alta | Analizar SNR y nivel de señal del enlace |
| Falla intermitente de fuente de alimentación / UPS | Media | Monitorear voltaje de salida del UPS |
| Bucle de red transitorio (STP inestable) | Media | Revisar logs de STP topology change |
| Problema en CPE / equipo del ISP | Media | Correlacionar con logs del proveedor |

### Patrón: Intermitencia nocturna o en horario de bajo uso
| Causa probable | Probabilidad | Cómo confirmar |
|----------------|-------------|----------------|
| Tareas programadas que saturan la red (backup, actualizaciones) | Alta | Revisar scheduler de servidores y endpoints |
| Mantenimiento no informado del ISP | Media | Consultar historial de mantenimientos con el proveedor |
| Reinicio automático de equipos (firmware update) | Media | Revisar logs de uptime de equipos |

## 4. Plan de captura de evidencia
| Paso | Herramienta | Qué capturar | Duración |
|------|-------------|-------------|---------|
| 1 | `ping -t <gateway>` + `ping -t 8.8.8.8` | Pérdida de paquetes con timestamp | Mínimo 24h continuas |
| 2 | `mtr --report-cycles 1000 <gateway WAN ISP>` | Latencia y pérdida por salto | Durante evento |
| 3 | SNMP polling cada 30s | Utilización de interfaz WAN y LAN, CPU, errores | 24h–72h |
| 4 | Logs del equipo de red | Topology changes, interface up/down, errores | Retroactivo + continuo |
| 5 | Wireshark / tcpdump | Captura completa en interfaz WAN durante evento | Activar al detectar inicio |
| 6 | Registro manual del usuario | Hora exacta, duración, lo que estaba haciendo | Cada evento |

## 5. Análisis de logs
### Indicadores clave a buscar en logs
```
# Cambios de estado de interfaz
%LINK-3-UPDOWN: Interface GigabitEthernet0/1, changed state to down

# Topology changes STP (posible loop)
%SPANTREE-2-LOOPGUARD_BLOCK
%SPANTREE-2-ROOTGUARD_BLOCK

# Errores de autenticación DHCP
%DHCPD-4-PING_CONFLICT

# Alta CPU
%SYS-2-MALLOCFAIL
%CPU_THRESHOLD-1-HIGH
```

## 6. Recomendaciones de resiliencia para aplicaciones

### Configuración de timeouts
| Aplicación / Servicio | Timeout actual | Timeout recomendado | Justificación |
|----------------------|---------------|--------------------|--------------  |
| Conexiones a base de datos | | 30 segundos | Tiempo suficiente para recuperación de enlace |
| Llamadas a APIs externas | | 10–15 segundos | Evitar bloqueo de hilos |
| Sesiones de usuario | | 5–10 minutos | Permitir reconexión sin pérdida de sesión |

### Implementación de retries
- **Retry con backoff exponencial**: esperar 1s, 2s, 4s, 8s entre intentos (máximo 3–5 reintentos)
- **Circuit breaker**: si el servicio falla N veces consecutivas, dejar de intentar y mostrar error controlado
- **Health check periódico**: verificar disponibilidad del servicio antes de usarlo, no solo al fallar
- **Timeout agresivo + retry**: mejor fallar rápido y reintentar que esperar indefinidamente

### Configuración de reconexión automática
| Componente | Configuración recomendada |
|------------|--------------------------|
| Pool de conexiones BD | `connection_timeout=30`, `pool_recycle=3600`, `pool_pre_ping=true` |
| Cliente HTTP | `retry=3`, `backoff_factor=2`, `timeout=(5, 30)` |
| VPN | Reconexión automática habilitada, DPD (Dead Peer Detection) activo |
| Sesiones de usuario web | Token con refresh automático, reconexión transparente |

## 7. Hallazgos y causa raíz identificada
| # | Causa raíz | Evidencia | Severidad | Solución |
|---|-----------|----------|-----------|---------|
| | | | 🔴 / 🟠 / 🟡 | |

## 8. Cronograma de resolución
| Acción | Responsable | Plazo | Estado |
|--------|-------------|-------|--------|
| | Cliente / Integrador / ISP | | Pendiente / En progreso / Completado |

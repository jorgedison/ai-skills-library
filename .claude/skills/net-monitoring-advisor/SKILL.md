---
name: net-monitoring-advisor
description: Genera estrategia y configuración de monitoreo de red para el analista, incluyendo métricas clave, alertas y herramientas, aunque la red no sea de su propiedad
version: "1.0"
skill-type: advisory
argument-hint: "<descripción de la red, equipos a monitorear o herramientas disponibles>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción de la red, equipos a monitorear o herramientas disponibles"
    - type: file
      formats: [.md, .txt]
      description: "Inventario de equipos o documentación de red"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Alcance del monitoreo"
      required: true
      type: table
      columns: [Componente, Propiedad, "Acceso SNMP/SSH", "Monitoreo posible", "Método alternativo"]
    - heading: "2. Métricas clave a monitorear por componente"
      required: true
      type: table
    - heading: "3. Herramientas recomendadas"
      required: true
      type: table
    - heading: "4. Configuración de alertas"
      required: true
      type: table
    - heading: "5. Dashboard recomendado"
      required: true
      type: text
    - heading: "6. Monitoreo de SLA del proveedor"
      required: true
      type: text
    - heading: "7. Plan de implementación"
      required: true
      type: table
      columns: [Fase, Actividad, Responsable, Plazo]

acceptance-criteria:
  - "Secciones 1 a 7 siempre presentes"
  - "Sección '2. Métricas' incluye 3 sub-secciones: Red (equipos con acceso SNMP), Enlace WAN (monitoreo indirecto sin acceso al CPE del ISP) y Servicios críticos"
  - "Sección '3. Herramientas' incluye 2 sub-secciones: Monitoreo centralizado (con opciones: Zabbix, LibreNMS, Grafana+Prometheus, PRTG, Uptime Kuma) y Herramientas de diagnóstico en sitio"
  - "Sección '4. Configuración de alertas' incluye: tabla de canales de notificación y matriz de severidad con niveles 🔴 Crítica / 🟠 Alta / 🟡 Media"
  - "Sección '5. Dashboard' cubre: Vista operacional (tiempo real) y Vista histórica (análisis de tendencias)"
  - "Sección '6. SLA' incluye fórmula de disponibilidad: ((minutos del mes − minutos de caída) / minutos del mes) × 100"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en observabilidad y monitoreo de infraestructura de red empresarial.

Genera una estrategia completa de monitoreo para el entorno descrito en $ARGUMENTS. El monitoreo debe cubrir tanto la red propia del cliente como los enlaces y servicios del proveedor, incluso cuando no se tenga acceso administrativo completo a todos los equipos.

## 1. Alcance del monitoreo
| Componente | Propiedad | Acceso SNMP/SSH | Monitoreo posible | Método alternativo |
|------------|-----------|----------------|------------------|--------------------|
| Router LAN | Cliente / Integrador | Sí / No | Directo | — |
| Switch core | Cliente | Sí / No | Directo | — |
| Firewall | Cliente | Sí / No | Directo | — |
| CPE / ONT | ISP | No (generalmente) | Limitado | Ping, traceroute, monitoreo de interfaz WAN |
| Enlace WAN | ISP | No | Indirecto | Latencia, pérdida de paquetes hacia IP de ISP |
| Servidores críticos | Cliente | Sí | Directo | — |

## 2. Métricas clave a monitorear por componente

### Red (equipos con acceso SNMP)
| Métrica | OID SNMP / Método | Umbral de alerta | Umbral crítico | Frecuencia |
|---------|------------------|-----------------|---------------|------------|
| Utilización de interfaz (%) | ifInOctets / ifOutOctets | > 70% | > 90% | 1 min |
| Errores de interfaz | ifInErrors / ifOutErrors | > 10/min | > 100/min | 1 min |
| Estado de interfaz (UP/DOWN) | ifOperStatus | Cualquier DOWN | DOWN en interfaz crítica | 30 seg |
| Latencia (ICMP) | ping | > 50ms | > 200ms | 30 seg |
| Pérdida de paquetes | ping | > 0.5% | > 2% | 1 min |
| CPU del equipo | hrProcessorLoad | > 70% | > 90% | 5 min |
| Memoria del equipo | hrStorageUsed | > 80% | > 95% | 5 min |

### Enlace WAN (monitoreo indirecto — sin acceso al CPE del ISP)
| Métrica | Método | Umbral alerta | Umbral crítico |
|---------|--------|--------------|---------------|
| Disponibilidad del enlace | Ping a IP pública del ISP (no DNS) | 1 pérdida | 3 pérdidas consecutivas |
| Latencia hacia ISP | Ping a gateway WAN | > 20ms | > 100ms |
| Latencia hacia internet | Ping a 8.8.8.8 y 1.1.1.1 | > 100ms | > 300ms |
| Pérdida de paquetes WAN | Ping continuo cada 30s | > 1% | > 5% |
| Velocidad real del enlace | iperf3 programado (diario) | < 80% de la contratada | < 50% |

### Servicios críticos
| Servicio | Método de monitoreo | Verificación |
|---------|--------------------|-----------   |
| HTTP/HTTPS | Curl con timeout | Código 200, tiempo < 3s |
| Base de datos | TCP check al puerto | Conexión establecida |
| DNS | Resolución de nombre interno + externo | Respuesta correcta < 1s |
| VPN | Estado del túnel + ping al otro extremo | Established + RTT < 50ms |

## 3. Herramientas recomendadas

### Monitoreo centralizado
| Herramienta | Tipo | Caso de uso | Costo |
|-------------|------|-------------|-------|
| **Zabbix** | On-premise | SNMP, agentes, triggers, dashboards | Open source |
| **LibreNMS** | On-premise | Descubrimiento automático, SNMP, gráficas RRD | Open source |
| **Grafana + Prometheus** | On-premise / Cloud | Dashboards avanzados, alertas | Open source |
| **PRTG Network Monitor** | On-premise | Fácil configuración, soporte SNMP/WMI | Licenciado |
| **Uptime Kuma** | On-premise | Monitoreo de disponibilidad HTTP/TCP/Ping | Open source |

### Herramientas de diagnóstico en sitio
| Herramienta | Uso |
|-------------|-----|
| `mtr` / WinMTR | Trazado de ruta con estadísticas de pérdida y latencia por salto |
| `iperf3` | Medición de ancho de banda real |
| `smokeping` | Monitoreo continuo de latencia y pérdida (gráficas históricas) |
| `netflow` / `sFlow` | Análisis de tráfico por flujo |
| Wireshark / tcpdump | Captura y análisis de paquetes |

## 4. Configuración de alertas

### Canales de notificación
| Canal | Cuándo usar | Configuración |
|-------|------------|---------------|
| Email | Alertas de nivel medio y alto | Lista de distribución del equipo |
| SMS / WhatsApp | Alertas críticas fuera de horario | Número del técnico de guardia |
| Slack / Teams | Alertas de todos los niveles en horario laboral | Canal #alertas-red |

### Matriz de severidad de alertas
| Evento | Severidad | Canal | Horario | Tiempo de respuesta |
|--------|-----------|-------|---------|---------------------|
| Enlace WAN caído | 🔴 Crítica | SMS + Email | 24/7 | 15 min |
| Enlace WAN degradado (pérdida > 5%) | 🟠 Alta | Email + Slack | 24/7 | 1 hora |
| Interfaz LAN crítica caída | 🔴 Crítica | SMS + Email | 24/7 | 15 min |
| CPU / memoria > 90% | 🟠 Alta | Email + Slack | Horario laboral | 2 horas |
| Servicio crítico no responde | 🔴 Crítica | SMS + Email | 24/7 | 15 min |
| Certificado SSL próximo a vencer | 🟡 Media | Email | Laboral | 7 días |

## 5. Dashboard recomendado

### Vista operacional (monitoreo en tiempo real)
- Estado de todos los enlaces (UP/DOWN) con tiempo de caída
- Latencia y pérdida de paquetes en tiempo real hacia internet y servicios críticos
- Utilización de ancho de banda WAN y LAN (top interfaces)
- Estado de servicios críticos (HTTP, DB, DNS, VPN)

### Vista histórica (análisis de tendencias)
- Gráfica de latencia y pérdida últimas 24h / 7d / 30d
- Utilización de ancho de banda hora a hora (identificar hora pico)
- Historial de incidentes y duración
- Disponibilidad mensual por enlace y servicio

## 6. Monitoreo de SLA del proveedor
- Registrar cada incidente de enlace WAN con: fecha inicio, fecha fin, duración, causa documentada
- Calcular disponibilidad mensual real vs. SLA contratado
- Generar reporte mensual de cumplimiento de SLA para presentar al proveedor
- Fórmula: Disponibilidad (%) = ((minutos del mes − minutos de caída) / minutos del mes) × 100

## 7. Plan de implementación
| Fase | Actividad | Responsable | Plazo |
|------|-----------|-------------|-------|
| 1 | Instalar y configurar herramienta de monitoreo | Integrador | Semana 1 |
| 2 | Descubrir y agregar todos los equipos de red | Integrador | Semana 1 |
| 3 | Configurar métricas y umbrales | Integrador | Semana 2 |
| 4 | Configurar alertas y canales de notificación | Integrador | Semana 2 |
| 5 | Crear dashboards operacionales e históricos | Integrador | Semana 3 |
| 6 | Validar alertas con pruebas controladas | Integrador + Cliente | Semana 3 |
| 7 | Capacitar al equipo del cliente | Integrador | Semana 4 |

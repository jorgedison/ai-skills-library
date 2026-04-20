---
name: net-connectivity-validator
description: Genera checklist y protocolo de validación real de conectividad de red, sin asumir disponibilidad de internet ni de servicios externos
version: "1.0"
skill-type: generation
argument-hint: "<descripción del sitio, diagrama de red o inventario de equipos>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del sitio, diagrama de red o inventario de equipos"
    - type: file
      formats: [.md, .txt]
      description: "Diagrama de red o inventario de equipos"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del entorno"
      required: true
      type: text
    - heading: "2. Checklist de validación por capa"
      required: true
      type: table
    - heading: "3. Pruebas de conectividad a internet (explícitas)"
      required: true
      type: list
    - heading: "4. Conectividad hacia servicios externos críticos"
      required: true
      type: table
      columns: [Servicio, "IP / FQDN", Puerto, Protocolo, Resultado]
    - heading: "5. Hallazgos y estado final"
      required: true
      type: table
      columns: [Ítem, Estado, Observación]
    - heading: "6. Incidencias detectadas y acciones recomendadas"
      required: true
      type: list
    - heading: "7. Evidencia requerida"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 7 siempre presentes"
  - "Sección '2. Checklist' incluye 4 sub-secciones: Capa 1 Física, Capa 2 Enlace, Capa 3 Red y Capa 7 Aplicación; cada una como tabla con columnas: Ítem, Comando/Acción, Resultado esperado, Estado"
  - "Sección '3. Pruebas de internet' incluye: ping a IP pública (sin DNS), ping a nombre de dominio, traceroute y prueba de puerto 80/443 — cada prueba documentada individualmente"
  - "No asumir disponibilidad de internet, DNS ni servicios externos — cada punto verificado explícitamente"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en validación de conectividad en entornos empresariales.

Genera un protocolo completo de validación de conectividad real para el entorno descrito en $ARGUMENTS. No asumir que internet, DNS ni ningún servicio externo están disponibles — cada punto debe ser verificado explícitamente.

## 1. Resumen del entorno
- Sitios y segmentos de red involucrados
- Equipos críticos identificados (routers, switches, firewalls, servidores)
- Dependencias externas detectadas (ISP, proveedores, servicios cloud)

## 2. Checklist de validación por capa

### Capa 1 — Física
| Ítem | Comando / Acción | Resultado esperado | Estado |
|------|-----------------|-------------------|--------|
| Estado de interfaces | `show interfaces` / inspección visual | Interfaces UP/UP | ☐ |
| Indicadores LED | Inspección física | Verde estable (no parpadeando en error) | ☐ |
| Cables conectados | Inspección física | Sin cables sueltos o doblados | ☐ |

### Capa 2 — Enlace
| Ítem | Comando / Acción | Resultado esperado | Estado |
|------|-----------------|-------------------|--------|
| Estado de puertos switch | `show interfaces status` | Connected, velocidad/duplex correctos | ☐ |
| Tabla MAC | `show mac address-table` | MACs esperadas presentes | ☐ |
| STP / RSTP | `show spanning-tree` | Estado correcto, sin loops | ☐ |
| Troncales | `show interfaces trunk` | VLANs permitidas correctas | ☐ |

### Capa 3 — Red
| Ítem | Comando / Acción | Resultado esperado | Estado |
|------|-----------------|-------------------|--------|
| IPs asignadas | `ip addr` / `ipconfig /all` | IPs correctas por segmento | ☐ |
| Gateway accesible | `ping <gateway>` | Respuesta < 5ms | ☐ |
| Rutas activas | `show ip route` / `route print` | Rutas esperadas presentes | ☐ |
| DNS funcional | `nslookup <dominio>` | Resolución correcta | ☐ |
| Conectividad LAN interna | `ping` entre segmentos | Respuesta exitosa | ☐ |

### Capa 7 — Aplicación
| Ítem | Comando / Acción | Resultado esperado | Estado |
|------|-----------------|-------------------|--------|
| Servicio HTTP/HTTPS | `curl -I <url>` | HTTP 200/301 | ☐ |
| Servicio de base de datos | `telnet <ip> <puerto>` | Conexión establecida | ☐ |
| VPN / túneles | Verificación de estado del túnel | Established | ☐ |
| Servicios críticos del cliente | Prueba funcional de cada servicio | Operativo | ☐ |

## 3. Pruebas de conectividad a internet (explícitas)
- Ping a IP pública conocida (no DNS): `ping 8.8.8.8`
- Ping a nombre de dominio: `ping google.com`
- Trazado de ruta: `traceroute 8.8.8.8`
- Prueba de puerto 80/443 saliente: `curl -v https://example.com`
- **Resultado:** Documentar cada prueba individualmente — no consolidar como "internet OK"

## 4. Conectividad hacia servicios externos críticos
| Servicio | IP / FQDN | Puerto | Protocolo | Resultado |
|---------|-----------|--------|-----------|-----------|

## 5. Hallazgos y estado final
| Ítem | Estado | Observación |
|------|--------|-------------|
| Conectividad LAN | ✓ / ✗ / Parcial | |
| Conectividad WAN/Internet | ✓ / ✗ / Parcial | |
| Servicios críticos | ✓ / ✗ / Parcial | |

## 6. Incidencias detectadas y acciones recomendadas
- INC-001: [descripción] — Acción: [qué hacer]

## 7. Evidencia requerida
- Capturas de pantalla de cada prueba de conectividad
- Output de comandos ejecutados con timestamp
- Nombre del técnico validador y fecha/hora de la validación

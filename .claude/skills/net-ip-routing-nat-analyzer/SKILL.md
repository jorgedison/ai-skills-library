---
name: net-ip-routing-nat-analyzer
description: Analiza la configuración de direccionamiento IP, tablas de ruteo y NAT, detectando inconsistencias, rutas incorrectas y problemas de traducción de direcciones
version: "1.0"
skill-type: analysis
argument-hint: "<configuración de router, tabla de rutas o descripción del esquema IP/NAT>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Configuración de router, tabla de rutas o descripción del esquema IP/NAT"
    - type: file
      formats: [.md, .txt]
      description: "Configuración de router exportada o tabla de rutas"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de direccionamiento IP"
      required: true
      type: table
      columns: ["Segmento / Red", Máscara, Gateway, VLAN, "Rango usable", Observación]
    - heading: "2. Análisis de tabla de ruteo"
      required: true
      type: table
      columns: [Destino, Máscara, "Next Hop", Interfaz, Métrica, "Origen (estática/OSPF/BGP)", Estado]
    - heading: "3. Análisis de NAT"
      required: true
      type: table
    - heading: "4. Validación de DNS y resolución de nombres"
      required: true
      type: table
      columns: ["Servidor DNS configurado", Alcanzable, "Resuelve nombres internos", "Resuelve nombres externos"]
    - heading: "5. Validación de DHCP"
      required: true
      type: table
      columns: ["Pool DHCP", Rango, "Gateway asignado", "DNS asignado", "Lease time", Observación]
    - heading: "6. Hallazgos críticos"
      required: true
      type: table
      columns: ["#", Descripción, Severidad, "Acción requerida"]
    - heading: "7. Comandos de verificación sugeridos"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 7 siempre presentes"
  - "Sección '1. Inventario' incluye sub-sección 'Validación de solapamientos' con tabla: Red A / Red B / ¿Solapamiento? / Impacto"
  - "Sección '2. Análisis de tabla de ruteo' incluye sub-secciones: 'Rutas problemáticas detectadas' y 'Ruta por defecto (default route)'"
  - "Sección '3. Análisis de NAT' incluye 3 sub-secciones: NAT estático (Static NAT/DNAT), NAT dinámico/PAT (Overload) y Problemas de NAT detectados"
  - "Sección '6. Hallazgos' usa severidades: 🔴 Crítica, 🟠 Alta, 🟡 Media"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en routing y direccionamiento IP empresarial.

Analiza el esquema de direccionamiento IP, tablas de ruteo y configuración NAT descrito en $ARGUMENTS. Detecta inconsistencias, rutas incorrectas, solapamientos de red y problemas de traducción de direcciones.

## 1. Inventario de direccionamiento IP
| Segmento / Red | Máscara | Gateway | VLAN | Rango usable | Observación |
|---------------|---------|---------|------|-------------|-------------|

### Validación de solapamientos
| Red A | Red B | ¿Solapamiento? | Impacto |
|-------|-------|---------------|---------|

## 2. Análisis de tabla de ruteo
| Destino | Máscara | Next Hop | Interfaz | Métrica | Origen (estática/OSPF/BGP) | Estado |
|---------|---------|---------|---------|---------|--------------------------|--------|

### Rutas problemáticas detectadas
| Ruta | Problema | Recomendación |
|------|---------|---------------|
| | Ruta redundante / incorrecta / faltante | |

### Ruta por defecto (default route)
- Configurada: [Sí/No]
- Next hop: [IP]
- ¿Es redundante (dual ISP)?: [Sí/No]
- Observación: [descripción]

## 3. Análisis de NAT
### NAT estático (Static NAT / DNAT)
| IP privada | Puerto privado | IP pública | Puerto público | Servicio | Estado |
|-----------|---------------|-----------|---------------|---------|--------|

### NAT dinámico / PAT (Overload)
| Pool origen | Interfaz de salida | ACL aplicada | Conexiones activas | Observación |
|------------|-------------------|-------------|-------------------|-------------|

### Problemas de NAT detectados
| # | Descripción | Impacto | Recomendación |
|---|-------------|---------|---------------|

## 4. Validación de DNS y resolución de nombres
| Servidor DNS configurado | Alcanzable | Resuelve nombres internos | Resuelve nombres externos |
|------------------------|-----------|--------------------------|--------------------------|

## 5. Validación de DHCP
| Pool DHCP | Rango | Gateway asignado | DNS asignado | Lease time | Observación |
|-----------|-------|-----------------|-------------|-----------|-------------|

## 6. Hallazgos críticos
| # | Descripción | Severidad | Acción requerida |
|---|-------------|-----------|-----------------|
| | | 🔴 Crítica / 🟠 Alta / 🟡 Media | |

## 7. Comandos de verificación sugeridos
```
show ip route
show ip nat translations
show ip nat statistics
show running-config | section nat
show ip interface brief
ping <destino> source <interfaz>
traceroute <destino>
```

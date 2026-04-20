---
name: net-vlan-segmentation-reviewer
description: Revisa la configuración de VLANs y segmentación de red, detectando errores de diseño, inconsistencias y riesgos de seguridad
version: "1.0"
skill-type: analysis
argument-hint: "<configuración de switch/router, diagrama de red o descripción de VLANs>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Configuración de switch/router, diagrama de red o descripción de VLANs"
    - type: file
      formats: [.md, .txt]
      description: "Configuración de switch/router exportada o diagrama de red"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Inventario de VLANs detectadas"
      required: true
      type: table
      columns: ["VLAN ID", Nombre, Propósito, "Segmento IP", Gateway, "Equipos asignados"]
    - heading: "2. Análisis de diseño de segmentación"
      required: true
      type: table
    - heading: "3. Problemas detectados"
      required: true
      type: table
      columns: ["#", Descripción, "Equipo afectado", Severidad, Recomendación]
    - heading: "4. Riesgos de seguridad por segmentación"
      required: true
      type: table
      columns: [Riesgo, "VLAN(s) involucrada(s)", Impacto, "Control recomendado"]
    - heading: "5. Validación de inter-VLAN routing"
      required: true
      type: text
    - heading: "6. Recomendaciones de mejora"
      required: true
      type: list
    - heading: "7. Comandos de verificación sugeridos"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 7 siempre presentes"
  - "Sección '2. Análisis de diseño' incluye 3 sub-secciones: 'Segmentación por zona funcional' (tabla con zonas: Usuarios, Servidores, Gestión/Management, VoIP, DMZ, IoT, Invitados/Guest), 'Validación de trunks y tagged ports' y 'Validación de VLAN nativa'"
  - "Sección '3. Problemas detectados' usa severidades: 🔴 Crítica, 🟠 Alta, 🟡 Media, 🔵 Baja"
  - "Sección '4. Riesgos' evalúa: VLAN hopping, comunicación no deseada entre segmentos, VLAN de gestión accesible desde usuarios, VLAN 1 en uso activo y tráfico broadcast excesivo"
  - "Sección '6. Recomendaciones' usa formato REC-NNN para cada recomendación"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en diseño y validación de segmentación de red empresarial.

Analiza la configuración de VLANs y segmentación de red descrita en $ARGUMENTS. Identifica errores de configuración, inconsistencias entre equipos y riesgos de seguridad por segmentación incorrecta.

## 1. Inventario de VLANs detectadas
| VLAN ID | Nombre | Propósito | Segmento IP | Gateway | Equipos asignados |
|---------|--------|-----------|------------|---------|-------------------|

## 2. Análisis de diseño de segmentación

### Segmentación por zona funcional
| Zona | VLANs asignadas | Correcto | Observación |
|------|----------------|---------|-------------|
| Usuarios / End Users | | | |
| Servidores | | | |
| Gestión / Management | | | |
| VoIP | | | |
| DMZ / Servicios externos | | | |
| IoT / Dispositivos especiales | | | |
| Invitados / Guest | | | |

### Validación de trunks y tagged ports
| Enlace | VLANs permitidas configuradas | VLANs requeridas | Diferencia |
|--------|------------------------------|-----------------|-----------|

### Validación de VLAN nativa
- VLAN nativa configurada: [valor]
- ¿Es distinta de VLAN 1?: [Sí/No]
- ¿Está presente en todos los trunks de forma consistente?: [Sí/No]

## 3. Problemas detectados
| # | Descripción | Equipo afectado | Severidad | Recomendación |
|---|-------------|----------------|-----------|---------------|
| | | | 🔴 Crítica / 🟠 Alta / 🟡 Media / 🔵 Baja | |

## 4. Riesgos de seguridad por segmentación
| Riesgo | VLAN(s) involucrada(s) | Impacto | Control recomendado |
|--------|----------------------|---------|---------------------|
| VLAN hopping posible | | | |
| Comunicación no deseada entre segmentos | | | |
| VLAN de gestión accesible desde usuarios | | | |
| VLAN 1 en uso activo | | | |
| Tráfico broadcast excesivo | | | |

## 5. Validación de inter-VLAN routing
- ¿Existe control de tráfico entre VLANs (ACL / firewall)?: [Sí/No]
- Rutas inter-VLAN permitidas sin restricción: [listar]
- Rutas inter-VLAN que deberían estar bloqueadas: [listar]

## 6. Recomendaciones de mejora
- REC-001: [descripción — qué cambiar y por qué]
- REC-002: [descripción]

## 7. Comandos de verificación sugeridos
```
show vlan brief
show interfaces trunk
show interfaces switchport
show spanning-tree vlan <id>
```

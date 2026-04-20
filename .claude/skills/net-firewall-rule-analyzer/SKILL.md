---
name: net-firewall-rule-analyzer
description: Analiza reglas de firewall (cliente y proveedor), detectando brechas de seguridad, reglas permisivas, redundancias y puertos críticos expuestos
version: "1.0"
skill-type: analysis
argument-hint: "<configuración de firewall, política de acceso o descripción de reglas>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Configuración de firewall, política de acceso o descripción de reglas"
    - type: file
      formats: [.md, .txt]
      description: "Configuración de firewall exportada o política de acceso"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Resumen del entorno de firewall"
      required: true
      type: text
    - heading: "2. Inventario de reglas analizadas"
      required: true
      type: table
      columns: ["# Regla", Origen, Destino, "Puerto / Protocolo", Acción, Descripción, Observación]
    - heading: "3. Análisis de seguridad por regla"
      required: true
      type: table
    - heading: "4. Validación de zonas de seguridad"
      required: true
      type: table
      columns: [Flujo, "¿Permitido?", "¿Debería estarlo?", Observación]
    - heading: "5. Validación de firewall del proveedor (GTD u otro)"
      required: true
      type: table
      columns: [Aspecto, Estado, Observación]
    - heading: "6. Hallazgos priorizados"
      required: true
      type: table
      columns: ["#", Descripción, Severidad, "Acción requerida", Responsable]
    - heading: "7. Recomendaciones generales"
      required: true
      type: list
    - heading: "8. Comandos de verificación sugeridos"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 8 siempre presentes"
  - "Sección '1. Resumen' incluye: equipos identificados, zonas definidas (LAN/WAN/DMZ/Guest/Management), política por defecto y si existe firewall de proveedor"
  - "Sección '3. Análisis' incluye 3 sub-secciones: 'Reglas críticas detectadas', 'Puertos de alto riesgo expuestos a internet' y 'Reglas redundantes o en sombra (shadowed rules)'"
  - "Sección '6. Hallazgos' clasifica por severidad: 🔴 Crítica, 🟠 Alta, 🟡 Media, 🔵 Baja; y asigna responsable: Cliente / Proveedor"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en seguridad perimetral y análisis de políticas de firewall empresarial.

Analiza las reglas de firewall descritas en $ARGUMENTS, tanto del lado del cliente como del proveedor. Identifica brechas de seguridad, reglas excesivamente permisivas, puertos críticos expuestos y redundancias.

## 1. Resumen del entorno de firewall
- Equipos de firewall identificados (marca, modelo, rol)
- Zonas de seguridad definidas (LAN, WAN, DMZ, Guest, Management)
- Política por defecto (deny-all / permit-all)
- ¿Existe firewall de proveedor (GTD u otro) adicional?: [Sí/No — describir]

## 2. Inventario de reglas analizadas
| # Regla | Origen | Destino | Puerto / Protocolo | Acción | Descripción | Observación |
|---------|--------|---------|-------------------|--------|-------------|-------------|

## 3. Análisis de seguridad por regla

### Reglas críticas detectadas
| Regla | Tipo de problema | Severidad | Recomendación |
|-------|----------------|-----------|---------------|
| ANY → ANY permit | Regla totalmente abierta | 🔴 Crítica | Restringir a origen/destino específicos |
| | Acceso a puerto de gestión desde red no administrativa | 🔴 Crítica | |
| | Puerto peligroso expuesto (Telnet 23, RDP 3389, SMB 445) | 🟠 Alta | |
| | Regla sin descripción/comentario | 🔵 Baja | |

### Puertos de alto riesgo expuestos a internet
| Puerto | Protocolo | Servicio | Regla que lo permite | Riesgo | Acción |
|--------|-----------|---------|---------------------|--------|--------|

### Reglas redundantes o en sombra (shadowed rules)
| Regla redundante | Regla que la cubre | Acción |
|----------------|-------------------|--------|

## 4. Validación de zonas de seguridad
| Flujo | ¿Permitido? | ¿Debería estarlo? | Observación |
|-------|------------|-------------------|-------------|
| LAN → WAN (salida general) | | | |
| WAN → LAN (entrada directa) | | | |
| LAN → DMZ | | | |
| DMZ → LAN | | | |
| Management → todos | | | |
| Guest → LAN interna | | | |

## 5. Validación de firewall del proveedor (GTD u otro)
| Aspecto | Estado | Observación |
|---------|--------|-------------|
| Reglas documentadas y entregadas al cliente | ✓ / ✗ | |
| Política por defecto conocida | ✓ / ✗ | |
| Proceso de solicitud de cambio de reglas definido | ✓ / ✗ | |
| SLA de respuesta para cambios de reglas | ✓ / ✗ | |
| Acceso de auditoría para el cliente | ✓ / ✗ | |

## 6. Hallazgos priorizados
| # | Descripción | Severidad | Acción requerida | Responsable |
|---|-------------|-----------|-----------------|-------------|
| | | 🔴 Crítica / 🟠 Alta / 🟡 Media / 🔵 Baja | | Cliente / Proveedor |

## 7. Recomendaciones generales
- Implementar política de mínimo privilegio en todas las reglas
- Revisar y depurar reglas sin usar (last hit = nunca)
- Documentar el propósito de cada regla con comentarios
- Establecer proceso formal de revisión periódica de reglas (trimestral)
- Habilitar logging en reglas críticas y de denegación

## 8. Comandos de verificación sugeridos
```
show access-list
show ip access-lists
show firewall statistics
show conn count
show nat detail
```

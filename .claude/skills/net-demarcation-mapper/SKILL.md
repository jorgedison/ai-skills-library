---
name: net-demarcation-mapper
description: Define y documenta los límites de responsabilidad de red entre el cliente, el integrador y el proveedor de telecomunicaciones (ISP/GTD), generando una matriz RACI clara
version: "1.0"
skill-type: generation
argument-hint: "<descripción del entorno de red, actores involucrados o contrato de servicio>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del entorno de red, actores involucrados o contrato de servicio"
    - type: file
      formats: [.md, .txt]
      description: "Documento de contrato de servicio o descripción del entorno"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Actores identificados"
      required: true
      type: table
      columns: [Actor, Organización, Rol, "Contacto técnico", "Contacto comercial"]
    - heading: "2. Mapa de demarcación por componente"
      required: true
      type: table
    - heading: "3. Matriz RACI de responsabilidades"
      required: true
      type: table
      columns: [Actividad, Cliente, Integrador, "ISP (GTD)"]
    - heading: "4. Definición de zonas de responsabilidad"
      required: true
      type: text
    - heading: "5. Procedimiento de escalamiento ante incidentes"
      required: true
      type: table
      columns: [Paso, Responsable, Acción, "Tiempo máximo"]
    - heading: "6. Zonas grises identificadas y resolución"
      required: true
      type: table
      columns: ["Zona gris", Descripción, "Resolución propuesta"]
    - heading: "7. Acuerdos de nivel de servicio (SLA) por actor"
      required: true
      type: table
      columns: [Actor, "Disponibilidad comprometida", "Tiempo de respuesta ante incidente crítico", "Tiempo de resolución"]
    - heading: "8. Documentos de referencia"
      required: true
      type: list

acceptance-criteria:
  - "Secciones 1 a 8 siempre presentes"
  - "Sección '2. Mapa de demarcación' incluye sub-sección 'Punto de demarcación físico (demarc point)' con tabla de componentes: Enlace WAN, Fibra de acceso, CPE/ONT, Red LAN"
  - "Sección '3. Matriz RACI' usa valores R (Responsable de ejecutar), A (Aprobador/Accountable), C (Consultado), I (Informado)"
  - "Sección '4. Definición de zonas' cubre las tres zonas: Proveedor (ISP/GTD), Integrador/Analista y Cliente"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en gestión de proveedores y definición de responsabilidades en redes empresariales.

Define y documenta la demarcación de responsabilidades para el entorno descrito en $ARGUMENTS. Genera una matriz RACI clara y un mapa de demarcación que evite zonas grises durante incidentes.

## 1. Actores identificados
| Actor | Organización | Rol | Contacto técnico | Contacto comercial |
|-------|-------------|-----|-----------------|-------------------|
| Cliente final | | Propietario del negocio | | |
| Integrador / Analista de red | | Responsable técnico del diseño e implementación | | |
| Proveedor ISP (ej. GTD) | | Proveedor de enlace y servicios de telecomunicaciones | | |
| Proveedor de equipos | | Soporte de hardware | | |

## 2. Mapa de demarcación por componente

### Punto de demarcación físico (demarc point)
| Componente | Lado del cliente | Lado del proveedor | Punto exacto de demarcación |
|------------|----------------|-------------------|-----------------------------|
| Enlace WAN | Router CPE en adelante | Desde OLT / DSLAM / antena | Puerto WAN del CPE / ONT |
| Fibra de acceso | — | Total | Roseta / patch panel de llegada |
| CPE / ONT | Cliente (si es propio) | Proveedor (si es arrendado) | Depende del contrato |
| Red LAN | Total | — | Puerto LAN del CPE / firewall |

## 3. Matriz RACI de responsabilidades

**R** = Responsable de ejecutar | **A** = Aprobador / Accountable | **C** = Consultado | **I** = Informado

| Actividad | Cliente | Integrador | ISP (GTD) |
|-----------|---------|------------|-----------|
| Provisión del enlace WAN | I | C | R / A |
| Configuración del CPE / ONT | I | C | R / A |
| Configuración del router LAN | I | R / A | I |
| Configuración del firewall | A | R | I |
| Configuración de VLANs y switches | I | R / A | — |
| Monitoreo del enlace WAN (SLA) | I | C | R / A |
| Monitoreo de red LAN | A | R | — |
| Resolución de incidentes en enlace WAN | I | C | R / A |
| Resolución de incidentes en LAN | A | R | — |
| Actualización de firmware CPE | I | C | R |
| Cambios en reglas de firewall ISP | A | C | R |
| Cambios en reglas de firewall cliente | A | R | — |
| Pruebas de failover WAN | A | R | C |
| Documentación de red | A | R | I |
| Gestión de IPs públicas | I | C | R / A |

## 4. Definición de zonas de responsabilidad

### Zona del proveedor (ISP / GTD)
- Todo lo que está antes del CPE / ONT (inclusive si es arrendado)
- Enlace de acceso físico (fibra, radio, cobre)
- Red de transporte del proveedor
- IPs públicas asignadas al cliente
- SLA de disponibilidad del enlace

### Zona del integrador / analista
- Configuración de routing entre CPE y red LAN
- Diseño y configuración de VLANs, switches y firewall del cliente
- Monitoreo de la red del cliente (aunque el enlace WAN sea del proveedor)
- Documentación técnica de la red
- Coordinación con el proveedor ante incidentes

### Zona del cliente
- Infraestructura física del sitio (rack, UPS, cableado interno)
- Equipos en sitio (servidores, terminales, impresoras)
- Aprobación de cambios en configuración
- Gestión de acceso físico al sitio para intervenciones

## 5. Procedimiento de escalamiento ante incidentes
| Paso | Responsable | Acción | Tiempo máximo |
|------|-------------|--------|---------------|
| 1 | Integrador | Diagnosticar si el problema es en LAN o WAN | 15 min |
| 2 | Integrador | Si es WAN: abrir ticket formal al ISP con evidencia | 30 min |
| 3 | ISP (GTD) | Acusar recibo del ticket y asignar técnico | Según SLA |
| 4 | Integrador | Informar al cliente el estado y responsable de resolución | Inmediato |
| 5 | Integrador | Escalar al cliente si el ISP no responde en tiempo | Según SLA |
| 6 | Integrador | Documentar el incidente y resolución en bitácora | Post-resolución |

## 6. Zonas grises identificadas y resolución
| Zona gris | Descripción | Resolución propuesta |
|-----------|-------------|---------------------|
| CPE arrendado | ¿Quién configura y mantiene el CPE del ISP? | Definir en contrato: ISP lo configura, integrador valida |
| Firewall del ISP | ¿El cliente puede ver las reglas? | Solicitar documento de reglas vigentes al ISP |
| Monitoreo WAN | ¿Quién monitorea la disponibilidad del enlace? | Integrador monitorea; ISP es responsable del SLA |
| Cableado de acometida | ¿Quién repara el cable entre el edificio y el rack? | Definir punto exacto de entrega en contrato |

## 7. Acuerdos de nivel de servicio (SLA) por actor
| Actor | Disponibilidad comprometida | Tiempo de respuesta ante incidente crítico | Tiempo de resolución |
|-------|----------------------------|------------------------------------------|---------------------|
| ISP (GTD) | % según contrato | h | h |
| Integrador | % según contrato | h | h |

## 8. Documentos de referencia
- Contrato de servicio con el ISP
- Orden de trabajo del integrador
- Plano de red actualizado con punto de demarcación marcado
- Matriz RACI firmada por las tres partes

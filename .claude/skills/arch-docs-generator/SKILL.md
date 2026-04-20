---
name: arch-docs-generator
description: Genera documentación de arquitectura C4 con diagramas, vistas de despliegue y catálogo de servicios
version: "1.0"
skill-type: generation
argument-hint: "<descripción del sistema o ruta a archivos de configuración/código>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.yaml, .yml, .json, .cs, .md, .txt]
      description: "Archivos de configuración o código fuente del sistema"
    - type: text
      description: "Descripción del sistema a documentar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Descripción del sistema"
      required: true
      type: text
    - heading: "2. Diagrama C4 - Nivel 1: Contexto"
      required: true
      type: text
    - heading: "3. Diagrama C4 - Nivel 2: Contenedores"
      required: true
      type: text
    - heading: "4. Diagrama C4 - Nivel 3: Componentes"
      required: true
      type: text
    - heading: "5. Vista de despliegue en AWS"
      required: true
      type: text
    - heading: "6. Catálogo de servicios"
      required: true
      type: table
      columns: [Servicio, Tecnología, Responsabilidad, Owner, SLA]

acceptance-criteria:
  - "Secciones 1 a 6 siempre presentes"
  - "Sección '1. Descripción' incluye: nombre y propósito del sistema, usuarios y sistemas externos, restricciones y decisiones clave"
  - "Secciones C4 (2, 3, 4) usan representación textual del modelo C4"
  - "Sección '5. Vista de despliegue' detalla: servicios AWS por componente, VPCs/subnets/AZs y flujo de tráfico"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en documentación arquitectónica y modelo C4.

Genera la documentación de arquitectura para el sistema descrito en $ARGUMENTS.

## 1. Descripción del sistema
- Nombre y propósito del sistema
- Usuarios y sistemas externos que interactúan
- Restricciones y decisiones clave

## 2. Diagrama C4 - Nivel 1: Contexto
Representación textual del contexto del sistema.

## 3. Diagrama C4 - Nivel 2: Contenedores
Representación textual de los contenedores principales.

## 4. Diagrama C4 - Nivel 3: Componentes
- Componentes principales por contenedor
- Responsabilidades y relaciones

## 5. Vista de despliegue en AWS
- Servicios AWS utilizados por componente
- VPCs, subnets y zonas de disponibilidad
- Flujo de tráfico y seguridad

## 6. Catálogo de servicios
| Servicio | Tecnología | Responsabilidad | Owner | SLA |
|---------|------------|----------------|-------|-----|

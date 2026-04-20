---
name: ops-architecture-advisor
description: Recomienda arquitectura AWS adecuada para un caso de uso específico
version: "1.0"
skill-type: advisory
argument-hint: "<caso de uso o requisito funcional>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: text
      description: "Caso de uso o requisito funcional a arquitecturar"
    - type: file
      formats: [.md, .txt]
      description: "Documento de requisitos o descripción del caso de uso"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Análisis del Caso de Uso"
      required: true
      type: text
    - heading: "2. Arquitectura Recomendada"
      required: true
      type: text
    - heading: "3. Alternativas Evaluadas"
      required: true
      type: table
      columns: [Opción, Pros, Contras, "Descartada por"]
    - heading: "4. Consideraciones por Capa"
      required: true
      type: text
    - heading: "5. CloudFormation"
      required: true
      type: text
    - heading: "6. Puntos de Decisión Pendientes"
      required: false
      type: list

acceptance-criteria:
  - "Secciones 1, 2, 3, 4 y 5 siempre presentes"
  - "Sección '2. Arquitectura Recomendada' incluye diagrama textual (servicios y flujo) y justificación de cada servicio seleccionado"
  - "Sección '4. Consideraciones por Capa' evalúa: Cómputo (EKS vs Lambda vs EC2), Almacenamiento (RDS vs DynamoDB vs S3) y Red (VPC, subnets, security groups)"
  - "Sección '5. CloudFormation' detalla stacks requeridos y dependencias entre stacks"
  - "Output escrito en español con secciones numeradas"
---

Evalúa el caso de uso proporcionado y recomienda la arquitectura cloud más adecuada dentro del stack disponible: EKS, Lambda, RDS, DynamoDB, EC2, CloudFormation.

Estructura tu recomendación así:

**1. Análisis del Caso de Uso**
- Patrón de carga (batch / real-time / event-driven)
- Requerimientos de disponibilidad y latencia

**2. Arquitectura Recomendada**
- Diagrama textual (servicios y flujo)
- Justificación de cada servicio seleccionado

**3. Alternativas Evaluadas**
| Opción | Pros | Contras | Descartada por |
|---|---|---|---|

**4. Consideraciones por Capa**
- Cómputo: EKS vs Lambda vs EC2
- Almacenamiento: RDS vs DynamoDB vs S3
- Red: VPC, subnets, security groups

**5. CloudFormation**
- Stacks requeridos
- Dependencias entre stacks
- Recursos mínimos a definir

**6. Puntos de Decisión Pendientes**
- Preguntas al arquitecto o al equipo de negocio

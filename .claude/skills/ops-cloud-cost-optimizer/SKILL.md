---
name: ops-cloud-cost-optimizer
description: Analiza consumo de recursos AWS detectando ineficiencias y generando recomendaciones de optimización de costos
version: "1.0"
skill-type: analysis
argument-hint: "<reporte de costos AWS o descripción de recursos actuales>"
allowed-tools: [Read, Bash, Glob]

input:
  accepts:
    - type: file
      formats: [.md, .txt, .json, .csv]
      description: "Reporte de costos AWS o descripción de recursos actuales"
    - type: text
      description: "Descripción inline de los recursos y consumo actual"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Análisis por categoría"
      required: true
      type: text

acceptance-criteria:
  - "Sección 'Análisis por categoría' siempre presente con sub-secciones: Cómputo, Almacenamiento y BD, Red"
  - "Cada recomendación incluye ahorro estimado mensual"
  - "Cada recomendación incluye comandos o templates para implementar el cambio"
  - "Output escrito en español"
---

Analiza el consumo de recursos cloud y genera recomendaciones de optimización de costos.

**Análisis por categoría:**

**Cómputo:**
- EC2: instancias sobredimensionadas (CPU < 20% promedio)
- EC2: instancias On-Demand que podrían ser Reserved o Spot
- Lambda: memory configurada vs utilizada
- EKS: node groups con recursos sin asignar

**Almacenamiento y BD:**
- RDS: instancias con baja utilización (< 30% CPU)
- DynamoDB: tablas con WCU/RCU aprovisionados vs utilizados
- S3: buckets sin lifecycle policies, storage class incorrecta
- EBS: volúmenes sin adjuntar (orphaned)

**Red:**
- NAT Gateways redundantes
- Transfer costs inter-AZ evitables
- Elastic IPs no asociadas

Entrega: ahorro estimado mensual por recomendación + comandos/templates para implementar.

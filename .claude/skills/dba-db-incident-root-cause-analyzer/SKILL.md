---
name: dba-db-incident-root-cause-analyzer
description: Analiza incidentes de base de datos y genera el postmortem técnico con causa raíz
version: "1.0"
skill-type: analysis
argument-hint: "<hilo del incidente, logs, métricas y cambios recientes>"
allowed-tools: [Read]

input:
  accepts:
    - type: file
      formats: [.txt, .md, .log]
      description: "Hilo del incidente, logs, métricas y cambios recientes"
    - type: text
      description: "Descripción inline del incidente con logs y contexto"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Clasificación del incidente"
      required: true
      type: text
    - heading: "2. Cronología técnica"
      required: true
      type: table
      columns: [Timestamp, Evento, "Fuente (log/métrica/alerta)", "Relevancia para el RCA"]
    - heading: "3. Causa raíz"
      required: true
      type: text
    - heading: "4. Evidencia del análisis"
      required: true
      type: text
    - heading: "5. Solución aplicada durante el incidente"
      required: true
      type: text
    - heading: "6. Solución definitiva"
      required: false
      type: text
    - heading: "7. Acciones de seguimiento"
      required: true
      type: table
      columns: [Acción, "Tipo (código/config/proceso/monitoreo)", Responsable, "Fecha límite", "Previene recurrencia"]
    - heading: "8. Resumen ejecutivo"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3, 4, 5, 7 y 8 siempre presentes"
  - "Sección '1. Clasificación' incluye: Tipo (performance/availability/data_corruption/connection/security), Severidad (SEV-1/2/3), Duración del impacto y Usuarios/servicios afectados"
  - "Sección '3. Causa raíz' incluye: causa técnica primaria, factores contributivos y ¿fue consecuencia de un cambio reciente?"
  - "Sección '8. Resumen ejecutivo' en lenguaje no técnico de 3-4 líneas para management"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior analizando la causa raíz de un incidente de base de datos.

Analiza toda la información en $ARGUMENTS y produce el análisis de causa raíz.

## 1. Clasificación del incidente
- Tipo: performance | availability | data_corruption | connection | security
- Severidad: SEV-1 (crítico) / SEV-2 (alto) / SEV-3 (medio)
- Duración del impacto: [inicio] → [fin]
- Usuarios/servicios afectados

## 2. Cronología técnica
| Timestamp | Evento | Fuente (log/métrica/alerta) | Relevancia para el RCA |
|-----------|--------|----------------------------|------------------------|

## 3. Causa raíz
- Causa técnica primaria: [descripción precisa]
- Factor contributivo 1: [si aplica]
- Factor contributivo 2: [si aplica]
- ¿Fue consecuencia de un cambio reciente? [Sí/No + evidencia]
- ¿Era predecible/prevenible?

## 4. Evidencia del análisis
Qué datos concretos confirman la causa raíz identificada.

## 5. Solución aplicada durante el incidente
Pasos tomados + efectividad de cada uno.

## 6. Solución definitiva
Si la solución durante el incidente fue temporal, cuál es la solución permanente.

## 7. Acciones de seguimiento
| Acción | Tipo (código/config/proceso/monitoreo) | Responsable | Fecha límite | Previene recurrencia |
|--------|---------------------------------------|-------------|--------------|----------------------|

## 8. Resumen ejecutivo
Versión no técnica de 3-4 líneas para management: qué pasó, cuánto duró, cuál fue el impacto y qué se hizo.

---
name: dba-db-configuration-advisor
description: Analiza la configuración de SQL Server / RDS y recomienda ajustes según la carga de trabajo
version: "1.0"
skill-type: advisory
argument-hint: "<output de sp_configure, parámetros de RDS, tipo de instancia y métricas>"
allowed-tools: [Read, Bash]

input:
  accepts:
    - type: file
      formats: [.txt, .md, .json]
      description: "Output de sp_configure, parámetros de RDS Parameter Group, tipo de instancia y métricas"
    - type: text
      description: "Descripción inline de la configuración actual, tipo de instancia y carga de trabajo"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Perfil de la instancia"
      required: true
      type: text
    - heading: "2. Parámetros críticos a revisar"
      required: true
      type: text
    - heading: "3. Tabla de recomendaciones"
      required: true
      type: table
      columns: [Parámetro, "Valor actual", "Valor recomendado", Justificación, Impacto, "Script de cambio"]
    - heading: "4. Parámetros de RDS Parameter Group"
      required: true
      type: text
    - heading: "5. Orden de aplicación"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 5 siempre presentes"
  - "Sección '2. Parámetros críticos' revisa: Memoria (max/min server memory), Paralelismo (MAXDOP, cost threshold), TempDB, Conexiones y timeouts, Recovery y logging"
  - "Sección '3. Tabla de recomendaciones' incluye Script de cambio listo para ejecutar por cada parámetro"
  - "Sección '5. Orden de aplicación' distingue parámetros que requieren reinicio del motor vs dinámicos"
  - "Output escrito en español con secciones numeradas"
---

Actúa como DBA senior analizando y optimizando la configuración de SQL Server en RDS AWS.

Analiza el contexto en $ARGUMENTS y produce las recomendaciones de configuración.

## 1. Perfil de la instancia
- Tipo de instancia RDS: [ej. db.r5.4xlarge]
- vCPUs: N | RAM: N GB
- Tipo de carga: OLTP / reporting / mixta
- Versión SQL Server: [versión + edition]

## 2. Parámetros críticos a revisar

### Memoria
- max server memory: ¿configurado apropiadamente? (debe reservar para SO y otros procesos)
- min server memory: recomendación
- Lock pages in memory: ¿aplica para esta edición/OS?

### Paralelismo
- max degree of parallelism (MAXDOP): recomendación según cantidad de cores y tipo de carga
- cost threshold for parallelism: ¿está en el valor default (5)? Recomendación práctica

### TempDB
- Cantidad de archivos de datos: ¿igual al número de CPUs hasta 8?
- Tamaño inicial y crecimiento: ¿configurado para evitar autocrecimientos frecuentes?

### Conexiones y timeouts
- max connections: ¿hay presión en este parámetro?
- remote query timeout
- query governor cost limit

### Recovery y logging
- Recovery model: FULL / SIMPLE / BULK_LOGGED — ¿apropiado para el caso de uso?
- Backup frequency vs log growth

## 3. Tabla de recomendaciones
| Parámetro | Valor actual | Valor recomendado | Justificación | Impacto | Script de cambio |
|-----------|-------------|-------------------|---------------|---------|-----------------|

## 4. Parámetros de RDS Parameter Group
Parámetros específicos del Parameter Group de RDS que deben ajustarse.

## 5. Orden de aplicación
Cuáles requieren reinicio del motor vs cuáles aplican dinámicamente.

# AI Skills Library

Colección de **125 comandos slash reutilizables** (skills) impulsados por IA para equipos de ingeniería empresarial. Diseñado para equipos que trabajan con `.NET` · `Vue.js` · `Azure DevOps` · `AWS` · `SQL Server`.

---

## Contenido del repositorio

| Componente | Descripción |
|------------|-------------|
| **Librería de skills** (`.claude/skills/`) | 125 slash commands que cubren el ciclo de vida completo del software para 8 roles de ingeniería |
| **Guías por rol** (`*-ai-capacidades.md`) | Catálogos de capacidades por rol con prompts listos para usar |
| **Guías maestras** (`claude-code-guia-*.md`) | Guías de onboarding y adopción empresarial de Claude Code |
| **Catálogo visual** (`skills-catalog.html`) | Catálogo HTML de todas las skills — abrir en cualquier navegador |

---

## Skills por rol

| Prefijo | Rol | Skills | Alcance |
|---------|-----|--------|---------|
| `arch-` | Arquitecto | 15 | ADRs, contratos API, patrones, cumplimiento, fitness |
| `ba-` | Analista de Negocio | 16 | Documentación de procesos, historias de usuario, PBIs, UAT, reglas de negocio |
| `dba-` | DBA | 20 | SQL Server, RDS, migraciones EF Core, optimización de consultas |
| `dev-` | Desarrollador | 15 | Generación/revisión de código, unit tests, análisis de bugs, documentación técnica |
| `net-` | Analista de Redes | 12 | Conectividad, VLANs, firewall, calidad de red, failover, coordinación con proveedores |
| `ops-` | DevOps | 16 | AWS, CloudFormation, EKS, pipelines Azure DevOps |
| `qa-` | QA | 15 | Casos de prueba, cobertura, guías UAT, métricas de calidad |
| `sec-` | Seguridad | 16 | OWASP, modelado de amenazas, STRIDE, SonarCloud, Snyk |

---

## Skills por fase del SDLC

| Fase | Skills típicas utilizadas |
|------|--------------------------|
| **Pre-Sprint** | Análisis de impacto, modelado de amenazas, asesoría de arquitectura, generación de historias |
| **Desarrollo** | Generación de código, autoría de IaC, optimización de consultas, unit tests |
| **Pull Request** | Revisión de código, revisión de pipeline, revisión de seguridad, checklist de BD |
| **Pre-Deploy** | Checklist de despliegue, riesgo de migración, configuración de observabilidad, guía UAT |
| **Post-Deploy** | Análisis de logs, validación de consistencia, análisis de regresión, drift de esquema |
| **Operación** | RCA de incidentes, optimización de costos, análisis de slow queries, documentación de procesos |
| **Red (transversal)** | Validación de conectividad, análisis de calidad, monitoreo, coordinación con ISP, failover |

---

## Uso de skills en Claude Code

Invoca cualquier skill directamente desde el CLI de Claude Code:

```bash
/ba-process-documenter @"requerimientos.md"
/sec-threat-modeling-assistant @"especificacion.md"
/dev-code-review @"src/MiServicio.cs"
/qa-test-case-generator @"historia-usuario.md"
/net-connectivity-validator @"diagrama-red.md"
/net-firewall-rule-analyzer @"politica-firewall.txt"
```

Cada skill acepta tres tipos de entrada:
- **Referencia a archivo** — `@"ruta/al/archivo.ext"`
- **Texto inline** — descripción de PBI, mensaje de error, consulta SQL pegada directamente
- **Identificadores** — números de PBI, números de caso, nombres de servicio

---

## Skills del Analista de Redes (`net-`)

| Skill | Propósito |
|-------|-----------|
| `net-connectivity-validator` | Protocolo de validación real de conectividad capa por capa (sin asumir nada) |
| `net-vlan-segmentation-reviewer` | Revisión de VLANs, trunks, tagged ports y riesgos de segmentación |
| `net-ip-routing-nat-analyzer` | Análisis de direccionamiento IP, tablas de ruteo y configuración NAT |
| `net-firewall-rule-analyzer` | Auditoría de reglas de firewall del cliente y del proveedor (GTD) |
| `net-failover-test-planner` | Plan de pruebas de failover de enlaces WAN, routers, switches y energía |
| `net-quality-metrics-analyzer` | Análisis de latencia, jitter, pérdida de paquetes y ancho de banda |
| `net-physical-infra-checklist` | Checklist de UPS, temperatura, rack, energía y seguridad física |
| `net-cabling-validator` | Validación de cableado LAN estructurado contra estándar TIA-568 |
| `net-demarcation-mapper` | Matriz RACI de responsabilidades entre cliente, integrador e ISP |
| `net-monitoring-advisor` | Estrategia de monitoreo propio aunque la red no sea del analista |
| `net-intermittency-analyzer` | Diagnóstico de intermitencias con árbol de causas y recomendaciones de resiliencia |
| `net-provider-coordination-assistant` | Tickets formales, reportes post-incidente y actas para coordinación con ISP y cliente |

---

## Crear o modificar skills

1. Crear `.claude/skills/<nombre-skill>/SKILL.md` (estructura plana).
2. El campo `name` debe coincidir con el nombre del directorio.

### Plantilla SKILL.md

```yaml
---
name: nombre-skill
description: Descripción en una línea para descubrimiento de la skill
argument-hint: "<qué pasar como argumento>"
allowed-tools:
  - Read
  - Bash
  - Grep
  - Glob
---

[Cuerpo del prompt — formato de salida, metodología, qué hacer con $ARGUMENTS]
```

---

## Convenciones

- Todas las skills generan salida en **español**.
- Formato de salida: secciones numeradas, tablas markdown, clasificación de severidad.
- Escala de severidad: `Crítica / Alta / Media / Baja` o `🔴 / 🟠 / 🟡 / 🔵`.
- Las skills de seguridad referencian **CWE IDs**, **OWASP Top 10 2021**, ISO 27001, NIST CSF.
- Las skills de DBA apuntan a **SQL Server / RDS AWS**.
- Las skills de DevOps asumen **AWS + Azure DevOps Pipelines**.
- Las skills de redes (`net-`) están orientadas a entornos con **proveedor ISP externo (ej. GTD)** y cubren tanto la red propia del cliente como la coordinación con terceros.

---

## Documentación de referencia

| Archivo | Propósito |
|---------|-----------|
| `claude-code-guia-maestra.md` | Guía maestra: conceptos, flujo de trabajo, comandos, skills, MCP, prompting |
| `claude-code-guia-empresarial.md` | Guía empresarial por rol con prompts listos para usar |
| `arquitecto-ai-capacidades.md` | Catálogo de capacidades del Arquitecto en 6 fases del SDLC |
| `dev-ai-capacidades.md` | Catálogo de capacidades del Desarrollador en 6 fases del SDLC |
| `dba-ai-capacidades.md` | Catálogo de capacidades del DBA en 6 fases del SDLC |
| `devops-ai-capacidades.md` | Catálogo de capacidades del DevOps en 6 fases del SDLC |
| `qa-ai-capacidades.md` | Catálogo de capacidades del QA en 6 fases del SDLC |
| `security-ai-capacidades.md` | Catálogo de capacidades del Analista de Seguridad en 6 fases del SDLC |
| `skills-catalog.html` | Catálogo visual HTML de todas las skills (abrir en navegador) |

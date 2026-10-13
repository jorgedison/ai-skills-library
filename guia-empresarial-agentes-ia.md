---
title: "Agentes IA para Ingeniería: Guía Empresarial"
subtitle: "Adopción operativa con Claude Code y Codex"
version: "1.0"
date: "2026-06"
stack: [".NET", "Vue.js", "Azure DevOps", "AWS", "SQL Server", "SonarCloud", "Snyk", "Wazuh", "Zabbix"]
runtime: ["Claude Code", "Codex"]
---

# Agentes IA para Ingeniería: Guía Empresarial

Esta guía define cómo adoptar la librería de skills en equipos de desarrollo, arquitectura, DBA, DevOps, redes, QA, seguridad, negocio y gestión.

El objetivo no es elegir una marca de agente, sino estandarizar el proceso:

- Mismo nombre de skill.
- Mismo contrato de entrada y salida.
- Mismo estándar de revisión.
- Diferente runtime según la herramienta disponible: Claude Code o Codex.

---

## 1. Principio de Adopción

La organización debe tratar las skills como activos de proceso, no como prompts sueltos.

Una skill representa:

- criterio experto reusable,
- formato de salida esperado,
- criterios de aceptación,
- límites de responsabilidad,
- trazabilidad para revisión humana.

---

## 2. Modelo Dual Claude/Codex

| Capa | Propósito | Responsable |
|------|-----------|-------------|
| `.claude/skills/` | Skill completa y canónica | Dueño del proceso o Tech Lead |
| `.agents/skills/` | Wrapper generado para Codex | Script de sincronización |
| `CLAUDE.md` | Instrucciones persistentes para Claude Code | Equipo técnico |
| `AGENTS.md` | Instrucciones persistentes para Codex | Equipo técnico |
| `SKILL-SPEC-SCHEMA.md` | Contrato SDD común | Arquitectura / Platform |
| `README.md` | Entrada pública del repo | Maintainers |

Regla empresarial: **ningún equipo debe mantener una copia separada de la misma skill para Codex**. Si la skill cambia, se modifica la canónica y se regeneran wrappers.

---

## 3. Roles y Casos de Uso

| Rol | Skills típicas | Uso esperado |
|-----|---------------|--------------|
| Arquitectura | `arch-*` | ADRs, impacto, contratos, resiliencia, deuda técnica |
| Negocio / BA | `ba-*` | Requerimientos, PBIs, reglas de negocio, UAT |
| DBA | `dba-*` | Migraciones, tuning, consistencia, backup, drift |
| Desarrollo | `dev-*` | Review, generación, tests, bugs, documentación |
| Redes | `net-*` | Conectividad, VLAN, firewall, failover, proveedor |
| DevOps | `ops-*` | IaC, pipelines, observabilidad, incidentes, costos |
| QA | `qa-*` | Casos de prueba, cobertura, regresión, reportes |
| Seguridad | `sec-*` | Threat modeling, OWASP, secretos, compliance |
| Documentación | `doc-*` | Resúmenes ejecutivos, manuales de usuario, especificación funcional y RNF |

---

## 4. Flujo por SDLC

| Fase | Objetivo | Skills recomendadas |
|------|----------|---------------------|
| Pre-Sprint | Refinar alcance y riesgos | `ba-*`, `arch-*`, `sec-security-impact-analyzer`, `dba-database-impact-analyzer` |
| Desarrollo | Diseñar, implementar y validar | `dev-*`, `dba-query-optimization-assistant`, `ops-iac-generator` |
| Pull Request | Revisar cambios antes de merge | `dev-code-review`, `sec-secure-coding-review-pr`, `ops-pipeline-review`, `dba-database-review-checklist` |
| Pre-Deploy | Reducir riesgo operativo | `ops-deployment-checklist`, `dba-migration-risk-analyzer`, `qa-smoke-test-checklist` |
| Post-Deploy | Confirmar salud y detectar regresión | `ops-log-analyzer`, `ops-metrics-analyzer`, `qa-regression-advisor`, `dba-schema-drift-detector` |
| Operación | Resolver incidentes y mejorar | `ops-incident-rca`, `sec-security-incident-rca`, `dba-db-incident-root-cause-analyzer` |

---

## 5. Uso Diario por Runtime

### Claude Code

```text
/dev-code-review @"src/MiServicio.cs"
/ops-pipeline-review @"azure-pipelines.yml"
/sec-threat-modeling-assistant @"docs/arquitectura.md"
```

### Codex

```text
$dev-code-review revisa src/MiServicio.cs
$ops-pipeline-review revisa azure-pipelines.yml
$sec-threat-modeling-assistant usa docs/arquitectura.md
```

Para Codex, también se puede abrir `/skills` y seleccionar la skill.

---

## 6. Gobierno y Responsabilidades

| Responsabilidad | Dueño sugerido |
|-----------------|----------------|
| Mantener contrato SDD | Arquitectura / Platform |
| Aprobar nuevas skills | Tech Lead del dominio |
| Revisar skills de seguridad | Security Lead |
| Revisar skills DBA | DBA Lead |
| Mantener wrappers Codex | Maintainer del repo |
| Auditar uso y métricas | Engineering Manager |
| Aprobar MCP/conectores | Seguridad + Platform |

---

## 7. Política de Calidad

Cada output generado por una skill debe cumplir:

- Español claro y accionable.
- Secciones esperadas por contrato.
- Severidad consistente cuando aplique.
- Evidencia concreta en análisis de código, logs, infraestructura o seguridad.
- Supuestos explícitos si falta contexto.
- Recomendaciones verificables.
- Revisión humana antes de cambios críticos.

---

## 8. Política de Seguridad

No se debe usar un agente para:

- exponer secretos en prompts,
- modificar producción sin aprobación,
- rotar credenciales sin proceso formal,
- cambiar lógica criptográfica sin revisión experta,
- ejecutar migraciones destructivas sin DBA,
- aprobar automáticamente hallazgos de seguridad críticos.

Los agentes pueden acelerar análisis y generación de artefactos, pero no reemplazan los controles de cambio.

---

## 9. Métricas de Adopción

| Métrica | Qué mide |
|--------|----------|
| Skills usadas por sprint | Adopción real por equipo |
| Tiempo de revisión de PR | Eficiencia en desarrollo |
| Hallazgos pre-merge | Prevención de defectos |
| Casos de prueba generados | Apoyo a QA |
| Incidentes con RCA asistido | Madurez operativa |
| Skills modificadas con validación | Salud del catálogo |
| Wrappers Codex sincronizados | Calidad multiplataforma |

---

## 10. Plan de Implementación

### Mes 1: Estandarización

- Publicar `README.md`, `AGENTS.md` y `CLAUDE.md`.
- Identificar las 10 skills más usadas.
- Definir responsables por dominio.
- Validar que Claude y Codex pueden invocar las mismas skills.

### Mes 2: Integración Operativa

- Incorporar skills al flujo de PR.
- Usar skills BA/QA en refinamiento.
- Usar skills Ops/DBA/Security antes de deploy.
- Empezar medición de métricas.

### Mes 3: Gobierno

- Establecer revisión mensual de skills.
- Auditar permisos, MCP y conectores.
- Agregar validadores automáticos al pipeline.
- Definir proceso para deprecación de skills.

### Mes 4+: Escalamiento

- Empaquetar distribución si se requiere.
- Crear dashboards de adopción.
- Incorporar evals con casos reales.
- Medir impacto por equipo.

---

## 11. Checklist de Onboarding por Equipo

- [ ] El equipo conoce la diferencia entre Claude Code y Codex.
- [ ] El equipo sabe invocar skills en ambos runtimes.
- [ ] Las instrucciones persistentes están disponibles en `CLAUDE.md` y `AGENTS.md`.
- [ ] Los responsables de skills están definidos.
- [ ] Los flujos críticos tienen revisión humana.
- [ ] Los wrappers Codex están sincronizados.
- [ ] Los usuarios saben dónde reportar mejoras o errores de una skill.

---

## 12. Documentos Relacionados

| Documento | Uso |
|----------|-----|
| `guia-maestra-agentes-ia.md` | Guía conceptual y operativa principal |
| `guia-empresarial-agentes-ia.md` | Adopción por equipos y gobierno |
| `SKILL-SPEC-SCHEMA.md` | Contrato formal de skills |
| `CLAUDE.md` | Instrucciones para Claude Code |
| `AGENTS.md` | Instrucciones para Codex |
| `claude-code-guia-maestra.md` | Referencia específica histórica de Claude Code |
| `claude-code-guia-empresarial.md` | Referencia empresarial histórica de Claude Code |

---
title: "Claude Code: Guía Empresarial de Ingeniería"
subtitle: "Uso operativo real para todos los equipos de la empresa"
version: "2.0"
date: "2026-03"
stack: [".NET", "Vue.js", "Azure DevOps", "AWS", "Serverless", "DynamoDB", "Lambda", "EKS", "RDS", "EC2", "CloudFormation", "SonarCloud", "Snyk", "Wazuh", "Zabbix"]
equipos: ["Desarrollo", "Infraestructura / BD / DevOps", "Seguridad", "Calidad (QA)", "Negocio", "Gestión de Proyectos", "Líderes técnicos"]
formats: ["Guía completa", "Póster one-page", "Layout visual", "Prompts listos", "Checklist de adopción"]
---

> **Nota de vigencia:** esta guía se conserva como referencia específica de Claude Code. Para el uso homologado actual con Claude Code y Codex, usar `guia-maestra-agentes-ia.md` y `guia-empresarial-agentes-ia.md`.

<!--
=============================================================
  MAPA DE CONTENIDO POR EQUIPO Y FORMATO
=============================================================

  DESARROLLO (.NET / Vue.js):
    → Secciones 2, 3, 4, Skills dev, Prompts D-01 a D-10

  INFRAESTRUCTURA / BD / DEVOPS (AWS / CloudFormation / EKS):
    → Secciones 5, 6, Skills infra, Prompts I-01 a I-12

  SEGURIDAD (SonarCloud / Snyk / Wazuh):
    → Sección 7, Skills seguridad, Prompts S-01 a S-08

  PIPELINES AZURE DEVOPS:
    → Sección 8, Skills DevOps, Prompts P-01 a P-08

  CALIDAD / QA:
    → Sección 9, Skills QA, Prompts Q-01 a Q-08

  NEGOCIO / ANALISTAS:
    → Sección 10, Skills negocio, Prompts N-01 a N-08

  GESTIÓN DE PROYECTOS:
    → Sección 11, Skills PM, Prompts PM-01 a PM-08

  SKILLS REUTILIZABLES:
    → Sección 12

  ADOPCIÓN Y ROLES:
    → Sección 13, Parte 4, Parte 5

  INFOGRAFÍA:
    → Parte 2 + Parte 3
=============================================================
-->

---

# Claude Code: Guía Empresarial de Ingeniería
## Uso operativo real para .NET · Vue.js · AWS · Azure DevOps · DevSecOps

> **No es un chatbot. Es una herramienta operativa.**
> Esta guía explica cómo cada equipo de la empresa — desarrollo, infraestructura, base de datos, DevOps, seguridad, QA, negocio y gestión de proyectos — puede usar Claude Code en sus flujos reales de trabajo.

---

## Índice

**Secciones por equipo**
1. [Por qué Claude Code cambia el trabajo de toda la organización](#1-por-qué-claude-code-cambia-el-trabajo-de-toda-la-organización)
2. [Desarrollo: .NET y Vue.js](#2-desarrollo-net-y-vuejs)
3. [Flujo de trabajo con contexto de proyecto](#3-flujo-de-trabajo-con-contexto-de-proyecto)
4. [CLAUDE.md — Memoria de proyecto por equipo](#4-claudemd--memoria-de-proyecto-por-equipo)
5. [Infraestructura: AWS, CloudFormation, EKS, Serverless, BD, DevOps](#5-infraestructura-aws-cloudformation-eks-serverless-bd-devops)
6. [Análisis de incidentes y logs](#6-análisis-de-incidentes-y-logs)
7. [Seguridad: SonarCloud, Snyk, Wazuh](#7-seguridad-sonarcloud-snyk-wazuh)
8. [Pipelines Azure DevOps](#8-pipelines-azure-devops)
9. [Calidad: diseño de casos de prueba y Test Plans](#9-calidad-diseño-de-casos-de-prueba-y-test-plans)
10. [Negocio: análisis de requerimientos y documentación funcional](#10-negocio-análisis-de-requerimientos-y-documentación-funcional)
11. [Gestión de proyectos: seguimiento y PBIs en Azure DevOps](#11-gestión-de-proyectos-seguimiento-y-pbis-en-azure-devops)
12. [Skills reutilizables por equipo](#12-skills-reutilizables-por-equipo)
13. [Matriz de adopción para todos los equipos](#13-matriz-de-adopción-para-todos-los-equipos)

**Prompts listos para usar**
- [Prompts de desarrollo](#prompts-de-desarrollo-net--vuejs)
- [Prompts de infraestructura / BD / DevOps](#prompts-de-infraestructura--bd--devops)
- [Prompts de seguridad](#prompts-de-seguridad)
- [Prompts de pipelines](#prompts-de-pipelines-y-devops)
- [Prompts de calidad / QA](#prompts-de-calidad--qa)
- [Prompts de negocio](#prompts-de-negocio)
- [Prompts de gestión de proyectos](#prompts-de-gestión-de-proyectos)
- [Prompts de documentación técnica](#prompts-de-documentación-técnica)

**Formatos de salida**
- [Parte 2: One-pager condensado](#parte-2--one-pager-condensado)
- [Parte 3: Layout visual del póster](#parte-3--layout-visual-del-póster)
- [Parte 4: Gobernanza empresarial](#parte-4--gobernanza-y-uso-seguro-empresarial)
- [Parte 5: Checklist por equipo](#parte-5--checklist-de-adopción-por-equipo)

---

## 1. Por qué Claude Code cambia el trabajo de toda la organización

<!-- USO: Slide de apertura · README de onboarding empresarial -->

### Impacto por equipo

Claude Code no es solo para desarrolladores. Cada equipo tiene un conjunto de tareas repetitivas, de alto esfuerzo y bajo valor diferencial que Claude puede absorber — liberando tiempo para el trabajo que realmente requiere criterio humano.

| Equipo | Tarea hoy (sin Claude) | Con Claude Code |
|--------|------------------------|-----------------|
| **Desarrollo** | Revisión de PR manual, variable en profundidad | Análisis consistente + reporte estructurado |
| **Infraestructura** | Documentación de stacks CloudFormation, post hoc | Generada desde templates YAML reales |
| **Base de datos** | Scripts de migración escritos a mano, sin revisión | Revisión automática + validación de impacto |
| **DevOps** | Diagnóstico de fallos de pipeline por lectura de logs | Análisis inmediato con contexto del código |
| **Seguridad** | Findings de Snyk/SonarCloud revisados uno a uno | Priorizados por riesgo real y contexto |
| **Calidad** | Casos de prueba redactados manualmente desde el PBI | Generados desde criterios de aceptación |
| **Negocio** | Requerimientos en texto libre, difíciles de estimar | Estructurados, con criterios y casos de prueba |
| **Gestión** | PBIs escritos desde reuniones, estimación subjetiva | PBIs estructurados desde especificaciones funcionales |

### La diferencia entre chat y herramienta operativa

```
CHAT NORMAL                    CLAUDE CODE
────────────────────────────────────────────────────────────
Preguntas y respuestas    →    Lee archivos, ejecuta, verifica
Sin memoria del proyecto  →    CLAUDE.md cargado en cada sesión
Fragmentos de código      →    Repositorio, pipeline y stack completos
Una tarea aislada         →    Flujo completo de trabajo
Sin conexión a sistemas   →    GitHub, Jira, Azure DevOps, AWS vía MCP
```

---

## 2. Desarrollo: .NET y Vue.js

<!-- USO: Guía técnica del equipo de desarrollo -->

### 2.1 Backend .NET

**Lo que Claude Code puede hacer con un proyecto .NET real:**
- Revisar PRs entendiendo la arquitectura completa (Clean Architecture, CQRS, DDD)
- Detectar N+1 queries, async/await incorrectos, fugas de recursos
- Generar tests unitarios e integración con xUnit/Moq/FluentAssertions
- Revisar migraciones de EF Core antes de aplicarlas en staging
- Documentar endpoints con OpenAPI 3.0 desde el código real
- Analizar handlers de Lambda: cold start, timeout, IAM scope

**Casos concretos de uso diario:**

```
"Lee el handler en /src/Functions/OrderProcessor.cs
y su configuración IAM en /cloudformation/functions.yaml.
Verifica:
1. ¿El rol IAM tiene solo los permisos que realmente usa el handler?
2. ¿El timeout y la memoria están bien configurados?
3. ¿El manejo de errores envía al DLQ correctamente?
No hagas cambios. Solo el análisis."
```

### 2.2 Frontend Vue.js

**Lo que Claude Code puede hacer:**
- Analizar el árbol de componentes, store Pinia, composables y llamadas API juntos
- Detectar watchers innecesarios, acceso directo al store desde componentes hoja
- Verificar consistencia del contrato con el backend (.NET ↔ Vue)
- Revisar manejo de estados loading/error/success
- Detectar XSS, datos sensibles en localStorage, secrets en código fuente

### 2.3 Revisión de PR full-stack

```
"Revisa el PR que toca:
- /src/Api/Controllers/OrderController.cs
- /src/frontend/views/OrderView.vue
- /src/frontend/stores/orderStore.ts

Verifica:
1. ¿El contrato del endpoint coincide con lo que espera el frontend?
2. ¿Los errores del backend son manejados en el frontend?
3. ¿Hay validaciones duplicadas o ausentes en alguno de los dos lados?
4. ¿Tests afectados por el cambio?

Genera reporte en tabla. Sin cambios."
```

---

## 3. Flujo de trabajo con contexto de proyecto

<!-- USO: Diagrama de flujo para onboarding -->

### El ciclo fundamental

```
LEER CONTEXTO → ANALIZAR → PLANIFICAR → APROBAR PLAN → EJECUTAR → VERIFICAR
   (Plan Mode)                (sin tocar)                           (tests)
```

**Regla de oro:** Claude Code nunca hace el primer cambio sin haber leído el contexto relevante. En proyectos empresariales esto es crítico: convenciones de equipo, patrones de arquitectura, restricciones de seguridad, módulos sensibles.

### Flujos por equipo

**Flujo de desarrollo (feature nueva)**
```
1. "Explora /src/Domain/ y explícame la arquitectura"
2. "Propón el plan para implementar [feature]. Sin tocar nada todavía"
3. [Revisar] → "Implementa el paso 1. Al terminar, corre dotnet test"
4. "Revisa el output de SonarLint en los archivos que cambiaste"
```

**Flujo de infraestructura (nuevo recurso AWS)**
```
1. "Lee el stack en /cloudformation/rds-stack.yaml"
2. "Propón los cambios para añadir la nueva subnet. Sin modificar nada"
3. [Revisar] → "Implementa y valida con cfn-lint"
4. "Genera la documentación del stack actualizado"
```

**Flujo de calidad (nuevo PBI)**
```
1. "Lee el PBI #[número] de Azure DevOps"
2. "Genera los casos de prueba en el formato del equipo"
3. "Estructura los escenarios para el archivo Excel de Test Plan"
4. "Identifica los riesgos de regresión en funcionalidades existentes"
```

**Flujo de negocio (análisis de requerimiento)**
```
1. "Lee el documento de requerimiento en [ruta]"
2. "Identifica ambigüedades y preguntas abiertas"
3. "Genera el análisis de impacto en módulos existentes"
4. "Redacta los criterios de aceptación en formato Given/When/Then"
```

**Flujo de gestión de proyectos**
```
1. "Lee las notas de la reunión en [ruta]"
2. "Extrae las tareas, dependencias y responsables"
3. "Genera los PBIs con el formato estándar del equipo"
4. "Estima el esfuerzo basándote en PBIs similares anteriores"
```

---

## 4. CLAUDE.md — Memoria de proyecto por equipo

<!-- USO: Templates para todos los proyectos y equipos -->

### Template para backend .NET

```markdown
# [Proyecto] — Backend .NET

## Stack
- .NET 8 + C# 12, ASP.NET Core Web API
- Entity Framework Core 8 (RDS SQL Server)
- MediatR (CQRS), FluentValidation, Serilog → CloudWatch
- Tests: xUnit + Moq + FluentAssertions

## Arquitectura
- Clean Architecture: Domain / Application / Infrastructure / API
- CQRS: Commands en /Application/Commands/, Queries en /Application/Queries/
- Repositorios en /Infrastructure/Persistence/ — nunca DbContext directo en handlers

## Convenciones críticas
- Todo async — nunca .Result ni .Wait()
- Excepciones de dominio heredan de DomainException
- Logging estructurado: Log.Information("{Event} {@Payload}", ...)
- Namespaces siguen la estructura de carpetas

## Comandos
- Build: `dotnet build`
- Tests unitarios: `dotnet test --filter Category=Unit`
- Tests integración: `dotnet test --filter Category=Integration`
- Migraciones: `dotnet ef migrations add [Name] --project Infrastructure`

## AWS
- Región: us-east-1
- Lambdas en /src/Functions/, stacks en /cloudformation/
- Secrets en AWS Secrets Manager (prefijo /prod/[servicio]/)
- Logs en CloudWatch: /aws/lambda/[function-name]

## Restricciones de seguridad
- NO modificar /src/Infrastructure/Security/ sin aprobación del security lead
- NO hardcodear connection strings — siempre desde IConfiguration
- NO cambiar configuraciones IAM directamente — solo vía CloudFormation
```

### Template para frontend Vue.js

```markdown
# [Proyecto] — Frontend Vue.js

## Stack
- Vue 3 + Composition API + TypeScript strict
- Pinia (store), Vue Router 4, Vite
- Vitest + Vue Test Utils
- Axios con interceptors en /src/lib/http.ts

## Convenciones
- Composables en /src/composables/ — nombre: use[Feature].ts
- Store en /src/stores/ — un archivo por dominio
- No acceder al store desde componentes hoja — props/emits
- Estados: loading | success | error — siempre los tres

## Comandos
- Dev: `npm run dev` | Tests: `npm run test` | Build: `npm run build`

## Seguridad
- Variables de entorno solo con prefijo VITE_PUBLIC_ — jamás secrets
- Todas las llamadas API pasan por /src/lib/http.ts
- No usar v-html con datos del usuario
```

### Template para infraestructura / BD / DevOps

```markdown
# [Proyecto] — Infraestructura, Base de Datos y DevOps

## Stack de infraestructura
- AWS CloudFormation (IaC principal)
- Región primaria: us-east-1, DR: us-west-2
- EKS [cluster-name], namespaces: [servicio]-[ambiente]
- Lambda (Node.js 20 / .NET 8), DynamoDB, RDS SQL Server, S3

## Estructura CloudFormation
- /cloudformation/stacks/        ← stacks individuales
- /cloudformation/nested/        ← stacks anidados reutilizables
- /cloudformation/environments/  ← parámetros por ambiente
- /cloudformation/environments/prod/ ← REQUIERE APROBACIÓN EXPLÍCITA

## Convenciones CloudFormation
- Nombres de recursos: [Proyecto][Ambiente][Recurso] (PascalCase en lógico, kebab en físico)
- Tags obligatorios: Project, Environment, Owner, CostCenter
- Outputs exportados con nombre: [Pila]-[Recurso]-[Propiedad]
- Parameters con Description y AllowedValues donde aplique

## Base de datos
- RDS SQL Server: [nombre-instancia], instancia [tipo]
- DynamoDB: tablas con naming [proyecto]-[entidad]-[ambiente]
- Migraciones: solo vía EF Core desde el pipeline, nunca manual en prod
- Backups RDS: 7 días en prod, 1 día en staging

## DevOps
- Pipeline principal: azure-pipelines.yml en raíz
- Stages: build → test → sonar → deploy-staging → approval → deploy-prod
- Artefactos: ACR (Azure Container Registry)
- Variables sensibles: solo en Variable Groups, nunca en YAML

## Restricciones
- NO hacer apply de stacks en prod desde local — solo vía pipeline
- NO modificar /cloudformation/environments/prod/ sin change management
- NO hacer cambios de schema en RDS producción sin DBA review
- NO usar latest como tag de imagen — siempre digest o versión semántica
```

### Template para calidad / QA

```markdown
# [Proyecto] — Equipo de Calidad

## Flujo de trabajo QA
- Fuente de requerimientos: PBIs en Azure DevOps
- Formato de casos de prueba: Excel con columnas [ver convención del equipo]
- Repositorio de casos: Azure DevOps Test Plans → Suite [nombre-proyecto]
- Herramienta de ejecución: Azure DevOps Test Plans

## Estructura de casos de prueba (Excel)
- ID: TC-[PBI#]-[Seq]
- Suite: [módulo/funcionalidad]
- Título: descripción breve del escenario
- Precondiciones: estado del sistema antes de ejecutar
- Pasos: acción por paso (numerados)
- Resultado esperado: por paso y al final
- Ambiente: Dev / Staging / Prod
- Prioridad: Alta / Media / Baja
- Tipo: Funcional / Regresión / Humo / Integración

## Criterios de aceptación
- Formato preferido: Given/When/Then (Gherkin)
- Los criterios vienen del PBI y son validados con negocio antes de crear casos

## Convenciones
- Cada PBI debe tener al menos: 1 caso positivo, 1 caso negativo, 1 caso borde
- Los casos de regresión se mantienen en la suite "Regresión" del proyecto
- Bugs encontrados: linkeados al caso de prueba que los detectó
```

### Template para negocio

```markdown
# [Proyecto] — Equipo de Negocio

## Rol del equipo
- Análisis de requerimientos desde perspectiva de negocio
- Entrega: documento funcional + criterios de aceptación + glosario
- Audiencia: desarrollo, QA, gestión de proyectos

## Formato de documentación funcional
- Contexto de negocio: por qué se necesita esta funcionalidad
- Actores: quién usa qué y para qué
- Flujo principal: paso a paso del happy path
- Flujos alternativos: variantes y excepciones
- Reglas de negocio: restricciones y cálculos específicos
- Criterios de aceptación: formato Given/When/Then
- Glosario: términos específicos del dominio

## Fuentes de información
- Reuniones con stakeholders (notas en /docs/reuniones/)
- Documentos existentes en [SharePoint/Confluence]
- PBIs y épicas anteriores como referencia de contexto
```

### Template para gestión de proyectos

```markdown
# [Proyecto] — Gestión de Proyectos

## Herramientas
- Seguimiento: Azure DevOps (Boards)
- Comunicación: Teams + canal [nombre]
- Documentación: Confluence / SharePoint

## Estructura de trabajo en Azure DevOps
- Epic → Feature → User Story (PBI) → Task
- Sprints: 2 semanas, inicio [día], cierre [día]
- Definition of Ready (DoR): criterios de aceptación + mockups si aplica + estimación
- Definition of Done (DoD): code review + tests QA + documentación actualizada

## Formato de PBI
- Título: [Verbo] + [Objeto] + [Contexto]
- Descripción: Como [rol], quiero [acción] para [beneficio]
- Criterios de aceptación: Given/When/Then
- Story Points: escala Fibonacci (1, 2, 3, 5, 8, 13)
- Estimación de QA: horas estimadas de prueba

## Convenciones de seguimiento
- Daily: actualizar estado de tasks en el día
- Sprint review: demo + actualización del board
- Impedimentos: tag [BLOCKER] en la task
```

---

## 5. Infraestructura: AWS, CloudFormation, EKS, Serverless, BD, DevOps

<!-- USO: Guía técnica para el equipo de infraestructura, BD y DevOps -->

### 5.1 CloudFormation

CloudFormation es el IaC principal para gestionar todos los recursos AWS. Claude Code puede leer stacks completos (incluyendo stacks anidados) y dar feedback contextual sobre seguridad, costos, naming y operación.

**Casos concretos:**
- Revisar templates antes de hacer deploy en staging o producción
- Detectar recursos sin tags obligatorios (Project, Environment, Owner, CostCenter)
- Verificar que los Security Groups siguen el principio de mínimo privilegio
- Detectar RDS sin Multi-AZ o sin encryption en ambientes de producción
- Revisar que los exports/imports entre stacks son correctos
- Detectar circular dependencies en stacks anidados
- Validar que los Parameters tienen Description y AllowedValues
- Generar documentación de arquitectura desde los templates

### 5.2 Base de datos (RDS SQL Server + DynamoDB)

**RDS SQL Server:**
- Revisar scripts de migración antes de ejecutarlos en staging
- Verificar que los cambios de schema son reversibles (tienen rollback)
- Detectar operaciones que pueden causar lock en tablas grandes
- Revisar que los índices añadidos son necesarios y están bien definidos
- Analizar queries lentas desde logs de RDS Performance Insights
- Verificar configuración de backup y Multi-AZ en el stack de CloudFormation

**DynamoDB:**
- Revisar el diseño de tablas y los patrones de acceso documentados
- Detectar queries que pueden causar full table scans (falta de índices)
- Revisar que los GSI/LSI están justificados por los accesos reales del código
- Detectar operaciones de escritura que pueden causar hot partitions
- Revisar TTL y configuración de streams

### 5.3 DevOps (pipelines, contenedores, deployment)

Dentro del equipo de infraestructura, el rol de DevOps se encarga de:
- Diseñar y mantener los pipelines de Azure DevOps
- Gestionar la estrategia de deployment (EKS, Lambda, EC2)
- Mantener los Dockerfiles y las imágenes base
- Configurar monitoreo en Zabbix y CloudWatch
- Gestionar los entornos de staging y producción

Claude Code puede asistir en todos estos flujos (ver también Sección 8).

### 5.4 Kubernetes / EKS

- Revisar resource requests y limits antes de aplicar un deployment
- Detectar imágenes con tag `latest` o sin digest
- Verificar liveness y readiness probes
- Analizar NetworkPolicies para detectar reglas permisivas
- Revisar RBAC: ServiceAccounts, Roles y RoleBindings

### 5.5 Lambda y Serverless

- Analizar cold start en handlers complejos
- Revisar que los roles IAM de Lambda tienen mínimo privilegio
- Verificar manejo de errores (DLQ, retries, dead letter)
- Revisar patrones de acceso a DynamoDB desde Lambdas
- Validar configuración de VPC para acceso a RDS

---

## 6. Análisis de incidentes y logs

<!-- USO: Runbook de on-call → SRE / DevOps / Infra -->

### Fase 1 — Triage rápido (primeros 5 minutos)

```
"Incidente activo. Servicio: [nombre]. Síntoma: [descripción].
Logs de CloudWatch (últimos 50):

[pega los logs]

Identifica rápido:
1. ¿Error nuevo o recurrente?
2. ¿Hay un patrón claro (mismo error, mismo Lambda, mismo timestamp)?
3. ¿Qué componente parece ser el origen?
No propongas soluciones todavía."
```

### Fase 2 — Análisis de causa raíz

```
"Basándote en los logs anteriores y en el archivo [ruta]:
- ¿El problema es de código o de infraestructura?
- ¿Hay un deploy reciente que pueda ser el origen?
- ¿El error es determinista o intermitente?
- ¿Afecta a todos los usuarios o a un subconjunto?"
```

### Fase 3 — Remediación

```
"Propón el fix más pequeño posible.
Restricciones: no cambiar interfaces públicas, no modificar schema de DynamoDB.
El fix debe ser reversible (feature flag si es posible).
Explica el riesgo de regresión de cada opción."
```

### Fase 4 — Postmortem

```
"Genera el postmortem con este formato:
## Resumen ejecutivo
## Cronología
## Causa raíz
## Impacto (usuarios, duración, severidad)
## Acciones durante el incidente
## Solución aplicada
## Acciones de seguimiento (dueño + fecha)
## Lecciones aprendidas

Hilo del incidente: [pega el hilo de Teams/Slack]"
```

---

## 7. Seguridad: SonarCloud, Snyk, Wazuh

<!-- USO: Guía del equipo de seguridad y DevSecOps -->

### SonarCloud — Priorización de findings

```
"Reporte de SonarCloud para PR #[número]:
[pega el reporte]

Código del archivo con más issues:
[pega el archivo]

Clasifica:
BLOCKER: bloquear el merge (vulnerabilidades reales, bugs críticos)
MAJOR: resolver en el sprint actual
MINOR: deuda técnica a planificar
FALSE_POSITIVE: justificación técnica

Para BLOCKER y MAJOR, propón la remediación exacta.
Tabla: Issue | Archivo | Severidad real | Acción | Fix"
```

### Snyk — Vulnerabilidades en dependencias

```
"Output de snyk test para [proyecto]:
[pega el output]

Plan de remediación priorizado:
P1 (esta semana): CVEs con exploit activo o críticos en prod
P2 (este sprint): High con fix disponible sin breaking changes
P3 (backlog): Medium/Low o sin fix disponible

Para P1/P2: paquete | versión actual | versión fix | breaking changes | pasos"
```

### Wazuh — Correlación de alertas

```
"Alertas de Wazuh (últimas 24h):
[pega las alertas]

Correlaciona y clasifica:
CRÍTICO: acción inmediata (posible compromiso activo)
ALTO: investigar en 2 horas
MEDIO: revisar en el día
BAJO: registrar y monitorear

Para CRÍTICO y ALTO: patrón observado + riesgo real + acciones de contención"
```

### Secrets scanning

```
"Escanea /src/ buscando secrets expuestos:
- API keys y tokens (Bearer, sk-, pk-, AKIA, ghp_)
- Connection strings con credenciales
- Private keys (BEGIN PRIVATE KEY)
- Passwords en config files
- Variables de entorno con valores sensibles en YAML

Reporta: archivo | línea | tipo | severidad
No muestres el valor del secret, solo su ubicación."
```

---

## 8. Pipelines Azure DevOps

<!-- USO: Guía del equipo DevOps (dentro de Infraestructura) -->

### Análisis de pipeline existente

```
"Lee azure-pipelines.yml.
Analiza:
ESTRUCTURA: ¿stages, jobs y steps bien organizados? ¿dependencias correctas?
SEGURIDAD: ¿secrets hardcodeados? ¿variables sensibles en Variable Groups?
EFICIENCIA: ¿pasos que pueden paralelizarse? ¿pasos redundantes?
CALIDAD: ¿Quality Gate de SonarCloud falla el pipeline? ¿Snyk bloquea en High?
DEPLOY: ¿approval gates antes de prod? ¿rollback definido?

Tabla: Categoría | Línea | Problema | Impacto | Recomendación"
```

### Generación de pipeline completo .NET

```
"Genera pipeline Azure DevOps para .NET 8 Web API con:
- Trigger: push a main y feature/*
- BUILD: dotnet restore, build, test con cobertura
- QUALITY: SonarCloud (VG 'sonar-credentials'), Snyk (VG 'snyk-credentials')
  → Falla si Quality Gate no pasa o si hay High/Critical en Snyk
- DOCKER: build + scan Trivy + push a ACR (VG 'acr-credentials')
- DEPLOY-STAGING: kubectl apply + smoke test
- DEPLOY-PROD: approval gate (grupo: tech-leads) + kubectl apply + verificación
- Notificación Teams en fallo (VG 'teams-webhook')
Secrets: siempre desde Variable Groups, nunca hardcodeados."
```

### Diagnóstico de fallo de pipeline

```
"El pipeline falló. Stage: [nombre]. Job: [nombre].
Log de error:
[pega el log]

YAML del stage:
[pega el YAML]

¿Es error de configuración del pipeline, de la app o de infraestructura?
¿Es reproducible o intermitente?
Propón la corrección exacta con el YAML corregido."
```

---

## 9. Calidad: diseño de casos de prueba y Test Plans

<!-- USO: Guía del equipo de QA -->

### El rol del equipo de calidad

El equipo de QA recibe los PBIs desde Azure DevOps, analiza los criterios de aceptación y diseña los casos de prueba. Los casos se documentan en archivos Excel con una estructura estándar y luego se cargan en Azure DevOps Test Plans para su ejecución.

Claude Code puede asistir en cada paso de este flujo:
- Analizar el PBI y detectar ambigüedades antes de diseñar los casos
- Generar los escenarios de prueba desde los criterios de aceptación
- Estructurar el Excel con el formato del equipo
- Identificar casos de regresión en funcionalidades relacionadas
- Generar test data consistente para los escenarios
- Detectar gaps en la cobertura de prueba

### Flujo QA con Claude Code

```
Paso 1: Analizar el PBI
→ "Lee el PBI #[número] de Azure DevOps [o pega el contenido].
   Identifica: ¿los criterios de aceptación son suficientemente específicos?
   ¿Hay ambigüedades que debo resolver con el equipo de negocio antes de diseñar los casos?"

Paso 2: Generar escenarios
→ "A partir de estos criterios de aceptación, genera todos los escenarios de prueba.
   Incluye: happy path, casos negativos, casos borde y casos de integración.
   Formato: columnas para el Excel del equipo"

Paso 3: Identificar regresiones
→ "Este PBI modifica [módulo/funcionalidad]. ¿Qué casos de prueba existentes
   pueden verse afectados por este cambio?"

Paso 4: Generar test data
→ "Genera un set de datos de prueba para los escenarios anteriores.
   Los datos deben cubrir todos los casos y ser coherentes entre sí."
```

### Estructura de casos de prueba (Excel)

Claude genera los casos en este formato exacto para copiar directamente al Excel del equipo:

```
| ID          | Suite        | Título                    | Precondiciones | Paso | Acción del paso | Resultado esperado | Prioridad | Tipo       | Ambiente |
|-------------|--------------|---------------------------|----------------|------|-----------------|-------------------|-----------|------------|----------|
| TC-PBI001-01| Checkout     | Compra exitosa con tarjeta| Usuario logueado| 1   | Ir a carrito    | Ver items          | Alta      | Funcional  | Staging  |
```

---

## 10. Negocio: análisis de requerimientos y documentación funcional

<!-- USO: Guía del equipo de negocio / analistas -->

### El rol del equipo de negocio

El equipo de negocio toma las necesidades de los stakeholders y las transforma en requerimientos funcionales estructurados que el equipo de desarrollo y QA pueden implementar. Claude Code puede asistir en:

- Estructurar notas de reuniones en requerimientos formales
- Detectar ambigüedades y preguntas sin responder en los requerimientos
- Analizar el impacto de un nuevo requerimiento en la funcionalidad existente
- Generar criterios de aceptación en formato Given/When/Then
- Crear el glosario de términos del dominio
- Comparar requerimientos nuevos con el comportamiento actual del sistema
- Generar preguntas de clarificación para stakeholders

### Valor diferencial para el equipo de negocio

El equipo de negocio normalmente no tiene acceso directo al código o la infraestructura. Claude Code permite que, con la configuración correcta, puedan:

- Preguntar "¿cómo funciona actualmente [módulo]?" y obtener la respuesta desde el código real
- Detectar si un requerimiento nuevo contradice una regla de negocio ya implementada
- Estimar el impacto técnico de un cambio funcional antes de presentarlo al equipo de desarrollo
- Generar documentación funcional que esté sincronizada con la implementación real

---

## 11. Gestión de proyectos: seguimiento y PBIs en Azure DevOps

<!-- USO: Guía del equipo de gestión de proyectos / Project Managers -->

### El rol del equipo de gestión

El equipo de gestión de proyectos da seguimiento al avance del proyecto, facilita la comunicación entre equipos y es responsable de crear y mantener los PBIs en Azure DevOps. Claude Code puede asistir en:

- Transformar notas de reunión en PBIs estructurados
- Verificar que los PBIs cumplen la Definition of Ready antes de entrar al sprint
- Generar reportes de estado del proyecto desde el board de Azure DevOps
- Identificar dependencias y riesgos entre PBIs
- Generar el contenido de las ceremonias (sprint planning, retrospectiva)
- Crear épicas y features desde documentos de negocio
- Detectar PBIs sin criterios de aceptación o sin estimación

### PBI bien formado — lo que Claude puede generar

```
Título: [Verbo] + [Objeto] + [Contexto de negocio]
Descripción: Como [rol], quiero [acción] para [beneficio medible]

Criterios de aceptación:
- DADO [precondición] CUANDO [acción del usuario] ENTONCES [resultado esperado]
- DADO [precondición] CUANDO [acción inválida] ENTONCES [mensaje de error específico]

Notas técnicas (para desarrollo):
- Módulos impactados: [lista]
- Dependencias de otros PBIs: [lista]
- Consideraciones de seguridad: [si aplica]

Estimación de esfuerzo:
- Story Points: [SP]
- Esfuerzo estimado QA: [horas]
```

---

## 12. Skills reutilizables por equipo

<!-- USO: Guía de implementación de skills -->

### Por qué las skills son la clave de la estandarización

Cuando un senior define una skill, todos los miembros del equipo trabajan con el mismo nivel de profundidad. Las skills se guardan en el repositorio (`.claude/skills/`) y se distribuyen con git.

### Estructura de skills por equipo

```
.claude/skills/
  desarrollo/
    review-pr-dotnet/SKILL.md
    review-pr-vue/SKILL.md
    generar-tests-unitarios/SKILL.md
    documentar-endpoint/SKILL.md
  infraestructura/
    review-cloudformation/SKILL.md
    review-k8s-manifest/SKILL.md
    review-migracion-bd/SKILL.md
    documentar-stack-cfn/SKILL.md
    generar-runbook/SKILL.md
  devops/
    analizar-pipeline-azdo/SKILL.md
    postmortem/SKILL.md
    review-dockerfile/SKILL.md
  seguridad/
    analizar-sonarcloud/SKILL.md
    analizar-snyk/SKILL.md
    revisar-iam-policies/SKILL.md
  calidad/
    generar-casos-prueba/SKILL.md
    revisar-cobertura-pbi/SKILL.md
    generar-test-data/SKILL.md
  negocio/
    estructurar-requerimiento/SKILL.md
    generar-criterios-aceptacion/SKILL.md
    analizar-impacto-funcional/SKILL.md
  gestion/
    generar-pbis/SKILL.md
    reporte-sprint/SKILL.md
    verificar-dor/SKILL.md
```

---

### Skill: Revisión de PR .NET

```yaml
# .claude/skills/desarrollo/review-pr-dotnet/SKILL.md
---
name: review-pr-dotnet
description: Revisa un PR de .NET siguiendo los estándares del equipo
allowed-tools: Read, Grep, Glob, Bash
argument-hint: [archivos cambiados]
---

Revisa los archivos .NET del PR.

1. SEGURIDAD: inyección SQL, secrets hardcodeados, validación de inputs, autorización
2. CORRECTITUD: async/await, manejo de excepciones, null safety, disposables
3. ARQUITECTURA: Clean Architecture, CQRS, SRP, convenciones del proyecto
4. TESTS: cobertura de los cambios, casos edge
5. CONVENCIONES: naming, estructura, logging estructurado

Tabla: Categoría | Archivo | Línea | Descripción | Severidad | Acción
Severidad: BLOCKER | MAJOR | MINOR | INFO
Conclusión: APROBADO / APROBADO CON CONDICIONES / RECHAZADO
```

---

### Skill: Revisión de stack CloudFormation

```yaml
# .claude/skills/infraestructura/review-cloudformation/SKILL.md
---
name: review-cloudformation
description: Revisa templates CloudFormation contra estándares de seguridad y convenciones
allowed-tools: Read, Grep, Glob, Bash
argument-hint: [archivo o directorio de templates]
---

Revisa los templates CloudFormation en $ARGUMENTS.

SEGURIDAD:
- [ ] Security Groups: sin 0.0.0.0/0 en puertos de gestión (22, 3389, 5432, 1433)
- [ ] S3: PublicAccessBlockConfiguration completo, BucketEncryption, Versioning
- [ ] RDS: MultiAZ en prod, StorageEncrypted, no PubliclyAccessible
- [ ] IAM: sin políticas con * en Action + * en Resource
- [ ] Lambda: sin variables de entorno con secrets en texto plano
- [ ] KMS: EnableKeyRotation: true

CONVENCIONES:
- [ ] Tags obligatorios en todos los recursos: Project, Environment, Owner, CostCenter
- [ ] Parameters con Description y AllowedValues donde aplique
- [ ] Outputs con Description y Export donde sea reutilizable
- [ ] Naming: [Proyecto][Ambiente][Recurso]

OPERACIÓN:
- [ ] DeletionPolicy en recursos de datos (RDS, DynamoDB, S3)
- [ ] Backup configurado en RDS (BackupRetentionPeriod ≥ 7 en prod)
- [ ] DynamoDB: PointInTimeRecoverySpecification habilitado en prod

Tabla: Recurso | Check | Estado | Impacto | Recomendación
```

---

### Skill: Revisión de manifest Kubernetes

```yaml
# .claude/skills/infraestructura/review-k8s-manifest/SKILL.md
---
name: review-k8s-manifest
description: Revisa manifests EKS contra estándares de seguridad y operación
allowed-tools: Read, Grep, Glob
argument-hint: [archivo o directorio de manifests]
---

Revisa los manifests en $ARGUMENTS.

SEGURIDAD:
- [ ] No imagen con tag latest — siempre digest o versión semántica
- [ ] securityContext: runAsNonRoot, readOnlyRootFilesystem, allowPrivilegeEscalation: false
- [ ] No hostNetwork, hostPID, hostIPC
- [ ] Secrets en ExternalSecrets/SecretStore, no en YAML

OPERACIÓN:
- [ ] resources.requests y resources.limits definidos
- [ ] liveness y readiness probes configurados
- [ ] PodDisruptionBudget para servicios críticos
- [ ] Estrategia RollingUpdate con maxUnavailable apropiado

RED:
- [ ] NetworkPolicy existe y restringe ingress/egress

Tabla: Recurso | Check | Estado | Recomendación
```

---

### Skill: Generación de casos de prueba QA

```yaml
# .claude/skills/calidad/generar-casos-prueba/SKILL.md
---
name: generar-casos-prueba
description: Genera casos de prueba desde un PBI de Azure DevOps
allowed-tools: Read
argument-hint: [contenido del PBI o ruta al documento]
---

A partir del PBI en $ARGUMENTS, genera los casos de prueba completos.

Para cada criterio de aceptación genera:
- Happy path (flujo principal exitoso)
- Caso negativo (input inválido, datos incorrectos)
- Caso borde (valores límite, condiciones extremas)
- Caso de integración (si aplica)

Formato de salida (columnas del Excel del equipo):
| ID | Suite | Título | Precondiciones | Pasos (numerados) | Resultado esperado | Prioridad | Tipo | Ambiente |

ID: TC-[PBI#]-[Secuencia]
Tipo: Funcional | Regresión | Humo | Integración
Prioridad: Alta | Media | Baja

Al final: lista de funcionalidades existentes que pueden verse afectadas
(candidatos a pruebas de regresión).
```

---

### Skill: Estructurar requerimiento de negocio

```yaml
# .claude/skills/negocio/estructurar-requerimiento/SKILL.md
---
name: estructurar-requerimiento
description: Transforma notas o descripción informal en un requerimiento funcional estructurado
allowed-tools: Read
argument-hint: [notas de reunión o descripción del requerimiento]
---

Transforma la información en $ARGUMENTS en un requerimiento funcional estructurado.

Estructura de salida:
## Contexto de negocio
¿Por qué se necesita esta funcionalidad? ¿Qué problema resuelve?

## Actores
¿Quién usa esta funcionalidad y con qué objetivo?

## Flujo principal (happy path)
Paso a paso del flujo esperado.

## Flujos alternativos
Variantes y excepciones al flujo principal.

## Reglas de negocio
Restricciones, cálculos y validaciones específicas.

## Criterios de aceptación
DADO [precondición] CUANDO [acción] ENTONCES [resultado]
(Mínimo 3 criterios: positivo, negativo, borde)

## Preguntas abiertas
Ambigüedades que requieren respuesta antes de iniciar desarrollo.

## Glosario
Términos específicos del dominio usados en este requerimiento.
```

---

### Skill: Generar PBIs desde requerimiento

```yaml
# .claude/skills/gestion/generar-pbis/SKILL.md
---
name: generar-pbis
description: Genera PBIs para Azure DevOps desde un requerimiento funcional
allowed-tools: Read
argument-hint: [documento de requerimiento funcional]
---

A partir del requerimiento en $ARGUMENTS, genera los PBIs para Azure DevOps.

Para cada PBI genera:

**Título:** [Verbo] + [Objeto] + [Contexto]
**Tipo:** User Story
**Épica/Feature:** [nombre del padre]
**Descripción:**
Como [rol], quiero [acción] para [beneficio medible].

**Criterios de aceptación:**
- DADO [X] CUANDO [Y] ENTONCES [Z]

**Notas técnicas:**
- Módulos impactados: [lista]
- Dependencias de otros PBIs: [si aplica]
- Consideraciones técnicas: [si aplica]

**Estimación:** [SP estimados con justificación breve]

Al final: diagrama de dependencias entre PBIs en Mermaid.
```

---

### Skill: Verificar Definition of Ready

```yaml
# .claude/skills/gestion/verificar-dor/SKILL.md
---
name: verificar-dor
description: Verifica si un PBI cumple la Definition of Ready antes del sprint planning
allowed-tools: Read
argument-hint: [contenido del PBI]
---

Verifica si el PBI en $ARGUMENTS cumple los criterios de Definition of Ready del equipo.

Checklist:
- [ ] Título descriptivo con verbo + objeto + contexto
- [ ] Descripción en formato: Como [rol], quiero [acción] para [beneficio]
- [ ] Al menos 3 criterios de aceptación en formato Given/When/Then
- [ ] Story Points estimados
- [ ] Mockups o wireframes adjuntos (si es funcionalidad de UI)
- [ ] Dependencias de otros PBIs identificadas
- [ ] Módulos técnicos impactados indicados
- [ ] Estimación de esfuerzo QA incluida
- [ ] Aprobado por el equipo de negocio

Para cada ítem: CUMPLE | NO CUMPLE | NO APLICA + comentario si no cumple.
Conclusión: LISTO PARA SPRINT | NECESITA AJUSTES (lista de los específicos)
```

---

### Skill: Postmortem de incidente

```yaml
# .claude/skills/devops/postmortem/SKILL.md
---
name: postmortem
description: Genera el documento de postmortem desde el hilo del incidente
allowed-tools: Read
argument-hint: [hilo del incidente o archivo con la información]
---

Genera el postmortem del incidente en $ARGUMENTS.

## Resumen ejecutivo (2–3 líneas para management)
## Severidad: SEV-1/2/3 | Tipo: disponibilidad/seguridad/datos/rendimiento
## Cronología: timestamp | evento | responsable
## Causa raíz: técnica + organizacional + proceso
## Impacto: usuarios afectados | duración | pérdida estimada si aplica
## Acciones durante el incidente
## Solución aplicada
## Acciones de seguimiento
| Acción | Responsable | Fecha límite | Estado |
## Qué salió bien
## Qué mejorar
## Lecciones aprendidas

Tono: técnico, sin buscar culpables, orientado a aprendizaje.
```

---

## 13. Matriz de adopción para todos los equipos

<!-- USO: Slide de roadmap en presentación ejecutiva -->

### Fases de adopción por equipo

| Fase | Desarrollo | Infra / BD / DevOps | Seguridad | Calidad (QA) | Negocio | Gestión |
|------|-----------|---------------------|-----------|--------------|---------|---------|
| **Sem 1–2** | CLAUDE.md + primeras revisiones de PR | CLAUDE.md de infra + primera revisión CloudFormation | Primer análisis SonarCloud/Snyk | CLAUDE.md QA + primeros casos desde PBI real | CLAUDE.md negocio + estructurar primer requerimiento | CLAUDE.md PM + generar primeros PBIs desde notas |
| **Sem 3–4** | Skills `review-pr-dotnet` y `review-pr-vue` activas | Skills `review-cloudformation` y `review-k8s` activas + `review-migracion-bd` | Skills de análisis de seguridad activas | Skill `generar-casos-prueba` activa, primeras pruebas en Test Plan | Skill `estructurar-requerimiento` activa | Skills `generar-pbis` y `verificar-dor` activas |
| **Mes 2** | Generación de tests, docs de endpoints, análisis de incidentes | Docs de CloudFormation generadas, runbooks creados, migraciones BD revisadas | Triage automatizado de vulnerabilidades | Generación de regresiones, test data, análisis de gaps | Análisis de impacto de requerimientos nuevos sobre módulos existentes | Reportes de sprint, verificación DoR automatizada |
| **Mes 3** | MCP GitHub conectado | MCP AWS CloudWatch/CloudFormation | MCP SonarCloud/Snyk | MCP Azure DevOps Test Plans (lectura de PBIs) | MCP Azure DevOps (lectura de épicas) | MCP Azure DevOps Boards (lectura de PBIs y sprints) |
| **Mes 4+** | Subagentes especializados | Agente de validación en CI/CD | Análisis en cada PR | Generación de regresiones desde cambios de código | Análisis funcional asistido sobre base de código | Dashboard de salud del proyecto asistido |

---

### Responsabilidades de adopción por rol

| Rol | Responsabilidad |
|-----|----------------|
| **Engineering Manager** | Define políticas de uso, aprueba MCP, distribuye settings.json, revisa métricas |
| **Tech Lead Desarrollo** | Crea CLAUDE.md del proyecto, define skills de revisión de código |
| **Tech Lead Infraestructura** | Crea CLAUDE.md de infra, define skills CloudFormation y K8s |
| **DBA / Data Engineer** | Define skills de revisión de migraciones y diseño de BD |
| **DevOps Engineer** | Define skills de pipelines, integra Claude en CI/CD |
| **Security Lead** | Define políticas MCP, valida skills de seguridad, aprueba integraciones |
| **QA Lead** | Define formato de Excel, crea skill `generar-casos-prueba`, valida outputs |
| **Analista de Negocio Senior** | Crea skills de estructuración de requerimientos, define plantillas |
| **Project Manager Senior** | Crea skills de PBIs, define formato estándar, integra con Azure DevOps |

---

## Prompts de desarrollo (.NET / Vue.js)

**D-01 — Revisión de endpoint .NET**
```
Lee [ruta/Controller.cs] y su handler en Application/.
Revisa:
1. Validación de inputs (¿usa FluentValidation? ¿cubre casos edge?)
2. Manejo de errores (¿HTTP status correctos?)
3. Autorización (¿[Authorize] apropiado?)
4. Logging (¿structured logging con los campos correctos?)
5. Tests existentes (¿cubren happy path y errores?)
Sin cambios. Solo análisis.
```

**D-02 — Generación de tests unitarios**
```
Genera tests unitarios para [NombreDeClase] con xUnit y Moq.
Casos: happy path, input nulo/vacío, error de BD (mock lanza excepción), [caso límite específico].
Patrón: Arrange-Act-Assert.
Mocks en /tests/Mocks/. Tests en /tests/Unit/[ruta equivalente].
```

**D-03 — Revisión de Lambda handler**
```
Lee el handler en /src/Functions/[nombre].cs y su configuración IAM en /cloudformation/functions.yaml.
Revisa:
1. ¿El rol IAM tiene solo los permisos que realmente usa?
2. ¿Timeout y memoria bien configurados para la carga esperada?
3. ¿El error handling envía al DLQ correctamente?
4. ¿Variables de entorno con secrets en texto plano?
5. ¿Configuración de VPC si necesita acceso a RDS?
```

**D-04 — Revisión de componente Vue.js**
```
Lee [ruta/Componente.vue] y su store relacionado.
Revisa:
1. ¿Accede directamente al store cuando debería recibir props?
2. ¿Watchers necesarios o hay solución más limpia con computed?
3. ¿Estados loading/error/success completos?
4. ¿Riesgo de memory leaks (listeners sin cleanup)?
5. ¿Tipos TypeScript suficientemente estrictos?
Tabla. Sin cambios.
```

**D-05 — Verificación de contrato API ↔ Frontend**
```
Lee el endpoint en [ruta/Controller.cs] y el composable en [ruta/useFeature.ts].
Verifica:
1. ¿El tipo de respuesta del frontend coincide con el DTO del backend?
2. ¿El frontend maneja todos los errores que puede devolver el endpoint?
3. ¿Campos opcionales/requeridos consistentes en ambos lados?
4. ¿Validaciones duplicadas o ausentes?
```

**D-06 — Análisis de impacto de refactor**
```
Quiero refactorizar [descripción] en [ruta].
Antes de hacer nada:
1. ¿Qué archivos dependen de lo que voy a cambiar?
2. ¿Qué tests van a romperse?
3. ¿Hay impacto en la API pública del servicio?
4. ¿Riesgo en producción?
Plan en etapas. Sin implementar todavía.
```

**D-07 — Documentación de API OpenAPI**
```
Lee el controller en [ruta] y genera documentación OpenAPI 3.0.
Para cada endpoint: descripción, request body con schema y ejemplos,
respuestas 200/400/401/403/404/500 con ejemplos, headers requeridos.
Formato: YAML válido OpenAPI 3.0.
```

**D-08 — Revisión de migración EF Core**
```
Lee la migración en [ruta/Migrations/XXX.cs].
Revisa:
1. ¿Tiene método Down() correcto para rollback?
2. ¿Hay operaciones destructivas (DROP, DELETE masivo)?
3. ¿Puede ejecutarse sin downtime en producción?
4. ¿Riesgo de lock en tablas grandes?
5. ¿Consistente con el modelo de dominio actual?
```

**D-09 — Análisis de seguridad OWASP**
```
Analiza [ruta] buscando vulnerabilidades OWASP Top 10:
- A01: Broken Access Control
- A02: Cryptographic Failures
- A03: Injection (SQL, command, LDAP)
- A05: Security Misconfiguration (CORS, headers, error messages)
Tabla: tipo | línea | descripción | severidad | remediación
```

**D-10 — Onboarding a módulo desconocido**
```
Necesito entender /[ruta/directorio/].
Explícame:
1. ¿Qué hace este módulo y su responsabilidad en el sistema?
2. ¿Entry points principales?
3. ¿Dependencias externas?
4. ¿Flujos más críticos?
5. ¿Deuda técnica evidente o áreas frágiles?
Termina con diagrama Mermaid del flujo principal.
```

---

## Prompts de infraestructura / BD / DevOps

**I-01 — Revisión de stack CloudFormation**
```
Lee los templates .yaml en [ruta/cloudformation/].
Revisa:
1. Recursos sin tags obligatorios: Project, Environment, Owner, CostCenter
2. Security Groups con reglas 0.0.0.0/0 en puertos de gestión
3. S3 buckets sin PublicAccessBlockConfiguration o sin BucketEncryption
4. IAM policies con * en Action + * en Resource
5. RDS sin MultiAZ o sin StorageEncrypted en producción
6. Lambda con secrets en texto plano en Environment Variables
Tabla: Recurso | LogicalId | Problema | Severidad | Línea | Recomendación
```

**I-02 — Documentación de stack CloudFormation**
```
Lee /cloudformation/[nombre-stack].yaml.
Genera documentación técnica con:
1. Descripción del stack y su propósito en la arquitectura
2. Tabla de parámetros: nombre | tipo | descripción | default | AllowedValues
3. Tabla de recursos creados: LogicalId | Tipo AWS | Descripción | Configuración clave
4. Tabla de outputs: nombre | descripción | exportado como
5. Dependencias de otros stacks (imports de exports)
6. Diagrama de recursos en Mermaid
7. Instrucciones de deploy con comandos AWS CLI
Formato: Markdown para Confluence.
```

**I-03 — Revisión de manifests Kubernetes**
```
Lee los manifests en [ruta/k8s/] para el servicio [nombre].
SEGURIDAD:
- ¿Imágenes con tag latest o sin digest?
- securityContext: runAsNonRoot, readOnlyRootFilesystem, allowPrivilegeEscalation
- ¿Secrets en YAML o en ExternalSecrets?
OPERACIÓN:
- resources.requests y limits en todos los containers
- liveness y readiness probes configurados
- PodDisruptionBudget existe para este servicio
RED:
- NetworkPolicy restringe ingress/egress
Checklist: OK | FALLA | ADVERTENCIA | NO APLICA
```

**I-04 — Revisión de IAM policies en CloudFormation**
```
Lee los recursos IAM en [ruta/cloudformation/].
Busca violaciones al principio de mínimo privilegio:
1. Roles con * en Action (lista los específicos)
2. Roles con * en Resource (¿debería ser ARN específico?)
3. Trust policies con Principal * o con cuentas externas no documentadas
4. Roles de Lambda con permisos de admin o PowerUser
Para cada hallazgo: LogicalId del rol | policy | acción problemática | recomendación de scope.
```

**I-05 — Revisión de script de migración SQL**
```
Lee el script de migración en [ruta].
Revisa:
1. ¿Tiene script de rollback correspondiente?
2. ¿Hay operaciones de ALTER TABLE en tablas con muchos registros (riesgo de lock)?
3. ¿Hay DROP de columnas o tablas (operación destructiva e irreversible)?
4. ¿Los índices nuevos se crean con ONLINE = ON para evitar bloqueos?
5. ¿Hay foreign keys que puedan causar errores si se aplica fuera de orden?
6. ¿El script es idempotente (puede ejecutarse más de una vez sin error)?
```

**I-06 — Análisis de diseño de tabla DynamoDB**
```
Lee la definición de la tabla en /cloudformation/ y los accesos en /src/.
Analiza:
1. ¿El partition key tiene buena cardinalidad para evitar hot partitions?
2. ¿Los GSI/LSI están justificados por los patrones de acceso reales en el código?
3. ¿Hay scans completos que podrían ser queries con índice?
4. ¿PointInTimeRecoverySpecification habilitado?
5. ¿TTL configurado para datos que deben expirar?
6. ¿Hay operaciones de escritura que comparten el mismo partition key (hot partition)?
```

**I-07 — Análisis de consulta SQL lenta**
```
Aquí está la consulta SQL que está causando lentitud:
[pega la query]

Y aquí está el plan de ejecución (EXPLAIN/EXPLAIN ANALYZE):
[pega el plan]

Analiza:
1. ¿Cuál es el bottleneck principal (full scan, missing index, join costoso)?
2. ¿Hay índices faltantes o índices existentes que no se están usando?
3. ¿La query puede reescribirse para ser más eficiente?
4. ¿Hay consideraciones de bloqueo que debamos tener en cuenta?
Propón la versión optimizada de la query y los índices recomendados.
```

**I-08 — Revisión de configuración RDS en CloudFormation**
```
Lee la definición de RDS en [ruta/cloudformation/rds-stack.yaml].
Verifica para ambiente de producción:
1. MultiAZ: true
2. StorageEncrypted: true
3. PubliclyAccessible: false
4. BackupRetentionPeriod: ≥ 7
5. DeletionPolicy: Snapshot (no Delete)
6. AutoMinorVersionUpgrade: configurado según política
7. EnhancedMonitoring habilitado
8. PerformanceInsights habilitado
9. VPC: subnets privadas, Security Group restrictivo
```

**I-09 — Revisión de Dockerfile**
```
Lee el Dockerfile en [ruta/].
Revisa:
1. ¿Usa multi-stage build para minimizar la imagen final?
2. ¿La imagen base es oficial con versión pinneada (no latest)?
3. ¿El proceso corre como non-root?
4. ¿Hay secrets copiados en alguna capa?
5. ¿El .dockerignore excluye archivos innecesarios?
6. ¿Las capas están ordenadas para maximizar cache (deps antes que código)?
Reporte + Dockerfile optimizado.
```

**I-10 — Generación de runbook operacional**
```
Lee los stacks en /cloudformation/ y los handlers en /src/Functions/.
Genera runbook operacional para el servicio [nombre]:
1. Componentes y dependencias con SLA
2. Procedimientos de health check
3. Procedimientos de escalado manual
4. Qué hacer si Lambda/RDS/EKS falla
5. Cómo hacer rollback de un deploy (CloudFormation stack rollback)
6. Logs y métricas clave con URLs de CloudWatch
7. Contactos de escalamiento
Formato: pasos ejecutables numerados.
```

**I-11 — Análisis de costos en CloudFormation**
```
Lee los stacks en [ruta/cloudformation/environments/prod/].
Identifica:
1. Instancias EC2/RDS sobredimensionadas para su uso típico
2. Recursos candidatos a Savings Plans o Reserved Instances
3. Recursos en running que podrían apagarse fuera de horario (dev/staging)
4. Snapshots o backups sin lifecycle policy
5. Data transfer entre AZs o regiones innecesario
Propón optimizaciones con estimación de ahorro por categoría.
```

**I-12 — Validación de estructura de stacks anidados**
```
Lee todos los templates en /cloudformation/.
Analiza la estructura de stacks anidados:
1. ¿Las dependencias entre stacks están bien definidas (DependsOn, imports/exports)?
2. ¿Hay circular dependencies potenciales?
3. ¿Los exports tienen nombres únicos y descriptivos?
4. ¿Los imports usan !ImportValue correctamente?
5. ¿El orden de deploy de los stacks está documentado?
Genera el diagrama de dependencias entre stacks en Mermaid.
```

---

## Prompts de seguridad

**S-01 — Triage SonarCloud**
```
Reporte SonarCloud para PR #[número]:
[pega el reporte]

Código del archivo con más issues:
[pega el archivo]

Clasifica: BLOCKER | MAJOR | MINOR | FALSE_POSITIVE con justificación.
Para BLOCKER y MAJOR: remediación exacta.
Tabla: Issue | Archivo | Severidad real | Acción | Fix
```

**S-02 — Plan de remediación Snyk**
```
Output de snyk test para [proyecto .NET / Vue.js]:
[pega el output]

Prioriza:
P1 (esta semana): CVEs con exploit activo o críticos en prod
P2 (este sprint): High con fix sin breaking changes
P3 (backlog): Medium/Low o sin fix

Para P1/P2: paquete | versión actual | versión fix | breaking changes | pasos
```

**S-03 — Revisión de IAM en CloudFormation**
```
Lee /cloudformation/modules/iam/ y /cloudformation/functions.yaml.
Aplica principio de mínimo privilegio:
1. Roles con permisos más amplios de lo necesario
2. Para cada rol, permisos específicos que realmente necesita (basado en el código)
3. Policy restrictiva en JSON para los 3 roles más problemáticos
```

**S-04 — Análisis de alertas Wazuh**
```
Alertas Wazuh (últimas 24h): [pega las alertas]

Correlaciona y clasifica:
CRÍTICO: acción inmediata | ALTO: 2 horas | MEDIO: en el día | BAJO: registrar

Para CRÍTICO y ALTO: patrón observado + riesgo real + acciones de contención
```

**S-05 — Secrets scanning**
```
Escanea /src/ buscando secrets: API keys (AKIA, Bearer, sk-), connection strings,
private keys, passwords en configs, variables de entorno sensibles en YAML.
Reporta: archivo | línea | tipo | severidad
No muestres los valores, solo ubicación y tipo.
```

**S-06 — Seguridad en .NET (OWASP)**
```
Lee Program.cs y middlewares en /src/Api/.
Verifica: HTTPS forzado, CORS no permisivo, headers de seguridad (HSTS, CSP, X-Frame-Options),
JWT validado correctamente (issuer, audience, expiry), rate limiting, error handling sin info sensible.
```

**S-07 — Revisión OWASP Vue.js**
```
Analiza /src/ buscando: v-html con datos sin sanitizar, datos sensibles en localStorage,
secrets en código fuente, llamadas a APIs externas sin validación, manejo inseguro de JWT.
Tabla: componente | línea | riesgo | fix
```

**S-08 — NetworkPolicies EKS**
```
Lee /k8s/network-policies/.
Verifica: deny-all por defecto en todos los namespaces, ingress restringido a pods necesarios,
egress restringido para servicios sin acceso a internet, reglas con selectors correctos,
servicios sin NetworkPolicy (permiten todo por defecto).
Tabla: Namespace/Servicio | Política actual | Problema | Recomendación
```

---

## Prompts de pipelines y DevOps

**P-01 — Análisis de pipeline Azure DevOps**
```
Lee azure-pipelines.yml.
Analiza ESTRUCTURA, SEGURIDAD (secrets hardcodeados, Variable Groups),
EFICIENCIA (paralelización, pasos redundantes), CALIDAD (Quality Gates),
DEPLOY (approval gates, rollback).
Tabla: Categoría | Línea | Problema | Impacto | Recomendación
```

**P-02 — Optimización de tiempo de pipeline**
```
Pipeline tarda [X] minutos. Tiempos por step:
[pega los tiempos]
YAML: [pega el YAML]
Los 3 bottlenecks más grandes. Para cada uno: tiempo actual | tiempo posible | estrategia | riesgo
```

**P-03 — Generación de pipeline .NET completo**
```
Pipeline Azure DevOps para .NET 8 Web API:
- BUILD: restore, build, test con cobertura
- QUALITY: SonarCloud (VG 'sonar-credentials'), Snyk (VG 'snyk-credentials')
  → Falla si Quality Gate no pasa o High/Critical en Snyk
- DOCKER: build + Trivy scan + push a ACR (VG 'acr-credentials')
- DEPLOY-STAGING: kubectl apply + smoke test automático
- DEPLOY-PROD: approval gate (grupo: tech-leads) + kubectl apply + verificación
- CloudFormation deploy si hay cambios en /cloudformation/
- Notificación Teams en fallo (VG 'teams-webhook')
```

**P-04 — Deploy de CloudFormation en pipeline**
```
Genera el stage de Azure DevOps para deploy de CloudFormation.
Requisitos:
- Validar templates con cfn-lint antes de deploy
- Deploy con --no-execute-changeset primero (revisar changeset)
- Approval gate para revisar el changeset
- Deploy efectivo solo tras aprobación
- Rollback automático si el deploy falla
- Notificación del resultado al canal de infraestructura
```

**P-05 — Diagnóstico de fallo de pipeline**
```
Pipeline falló. Stage: [nombre]. Log: [pega el log]
YAML del stage: [pega el YAML]
¿Error de pipeline, app o infraestructura? ¿Reproducible o intermitente?
Corrección exacta con YAML corregido.
```

**P-06 — Template reutilizable de seguridad**
```
Crea template Azure DevOps para análisis de seguridad reutilizable:
- Snyk test (parámetro: severity threshold, lenguaje)
- SonarCloud (parámetro: project key, organization)
- cfn-lint para CloudFormation (parámetro: habilitado/deshabilitado)
- Trivy para imágenes (parámetro: imagen a escanear)
- Publicación de reportes como artefactos
```

**P-07 — Revisión de estrategia de deployment**
```
Lee los jobs de deploy en azure-pipelines.yml y los manifests en /k8s/.
¿Hay riesgo de downtime? ¿El health check post-deploy detecta regresiones?
¿Rollback automático si falla? ¿Feature flags disponibles?
Para CloudFormation: ¿hay estrategia de changeset review definida?
```

**P-08 — Auditoría de Variable Groups y secrets**
```
Revisa el pipeline YAML buscando: variables hardcodeadas que deberían estar en VG,
secrets referenciados incorrectamente, steps que hacen echo de variables sensibles,
scripts donde secrets pueden aparecer en logs.
Inventario: variable | tipo (secret/config) | ubicación actual | corrección
```

---

## Prompts de calidad / QA

**Q-01 — Generación de casos de prueba desde PBI**
```
PBI #[número] — [título]:
[pega el contenido completo del PBI con criterios de aceptación]

Genera todos los casos de prueba con este formato (columnas del Excel del equipo):
| ID | Suite | Título | Precondiciones | Pasos | Resultado esperado | Prioridad | Tipo | Ambiente |

Incluye: happy path, casos negativos, casos borde, casos de integración.
ID: TC-[PBI#]-[Secuencia].
Al final: lista de funcionalidades existentes que pueden requerir regresión.
```

**Q-02 — Análisis de ambigüedades en PBI**
```
Lee el PBI #[número]:
[pega el contenido]

Antes de diseñar los casos de prueba, identifica:
1. ¿Los criterios de aceptación son suficientemente específicos para diseñar casos?
2. ¿Qué escenarios no están cubiertos en los criterios actuales?
3. ¿Hay comportamientos ambiguos que necesitan respuesta del equipo de negocio?
4. ¿Qué datos de prueba se van a necesitar?
Genera una lista de preguntas concretas para resolver con negocio antes de continuar.
```

**Q-03 — Revisión de cobertura de casos de prueba**
```
Aquí están los casos de prueba diseñados para el PBI #[número]:
[pega los casos]

Y aquí están los criterios de aceptación del PBI:
[pega los criterios]

Verifica:
1. ¿Cada criterio de aceptación tiene al menos un caso de prueba?
2. ¿Hay escenarios de error no cubiertos?
3. ¿Los casos de borde (valores límite, campos vacíos, máximos) están cubiertos?
4. ¿Hay casos de integración con otros módulos que deberían incluirse?
```

**Q-04 — Generación de test data**
```
Genera un set de datos de prueba para los casos:
[pega los casos de prueba]

El test data debe:
- Cubrir todos los escenarios (positivos, negativos, borde)
- Ser coherente entre casos relacionados (mismo usuario, mismo orden, etc.)
- Incluir datos para casos límite: valores mínimos, máximos, nulos, strings vacíos
- Respetar las restricciones de negocio: [lista las restricciones relevantes]
Formato: tabla con los datos organizados por caso de prueba.
```

**Q-05 — Identificación de casos de regresión**
```
El PBI #[número] modifica el módulo [nombre].
Lee el código relacionado en [ruta/].

Identifica qué funcionalidades existentes pueden verse afectadas por este cambio:
1. ¿Qué otras funcionalidades usan el mismo código que se está modificando?
2. ¿Hay integraciones entre módulos que puedan verse impactadas?
3. ¿Qué casos de prueba existentes en la suite de regresión deben ejecutarse?
4. ¿Hay nuevos casos de regresión que agregar a la suite?
```

**Q-06 — Revisión de criterios de aceptación antes del sprint**
```
Estos PBIs entran al sprint la próxima semana:
[lista de PBIs con sus criterios]

Para cada uno, verifica si los criterios de aceptación son:
- Específicos (¿se puede diseñar un caso de prueba concreto?)
- Medibles (¿el resultado es verificable objetivamente?)
- Completos (¿cubren happy path, negativos y bordes?)
Lista los criterios que necesitan ser refinados antes del sprint planning.
```

**Q-07 — Formato Excel de casos de prueba**
```
Convierte los siguientes casos de prueba al formato Excel del equipo:
[pega los casos en cualquier formato]

Columnas requeridas:
ID | Suite | Título | Precondiciones | Paso 1 | Paso 2 | ... | Paso N |
Resultado esperado | Prioridad (Alta/Media/Baja) | Tipo (Funcional/Regresión/Humo/Integración) | Ambiente

Genera en formato de tabla Markdown perfectamente alineada para copiar al Excel.
```

**Q-08 — Análisis de bug para QA**
```
Se encontró el siguiente bug durante las pruebas:
Caso de prueba: [ID del caso]
Pasos ejecutados: [describe los pasos]
Resultado obtenido: [lo que pasó]
Resultado esperado: [lo que debería pasar]
Ambiente: [dev/staging/prod]

Ayúdame a:
1. Redactar el reporte de bug con toda la información necesaria para el equipo de desarrollo
2. Identificar si hay otros casos de prueba relacionados que podrían estar afectados
3. Determinar la prioridad del bug basándome en el impacto en el negocio
```

---

## Prompts de negocio

**N-01 — Estructurar requerimiento desde notas de reunión**
```
Aquí están las notas de la reunión con el stakeholder:
[pega las notas]

Genera un requerimiento funcional estructurado con:
1. Contexto de negocio: ¿por qué se necesita?
2. Actores: ¿quién usa qué y para qué?
3. Flujo principal paso a paso
4. Flujos alternativos y excepciones
5. Reglas de negocio específicas
6. Criterios de aceptación en formato Given/When/Then (mínimo 3)
7. Preguntas abiertas que debo resolver antes de entregar a desarrollo
8. Glosario de términos del dominio
```

**N-02 — Detección de ambigüedades en requerimiento**
```
Lee este documento de requerimiento:
[pega el documento]

Identifica:
1. Afirmaciones vagas o sin criterio objetivo ("rápido", "fácil", "intuitivo")
2. Escenarios no cubiertos (¿qué pasa si el usuario hace X?)
3. Conflictos con reglas de negocio existentes
4. Términos del dominio usados sin definir
5. Suposiciones implícitas que deberían ser explícitas
Genera una lista de preguntas concretas ordenadas por prioridad para resolver con el stakeholder.
```

**N-03 — Análisis de impacto funcional**
```
Se requiere implementar [descripción del requerimiento nuevo].
Lee el código del módulo relacionado en [ruta/].

¿Cómo funciona actualmente la funcionalidad relacionada?
¿El nuevo requerimiento contradice alguna regla de negocio ya implementada?
¿Qué módulos existentes se verían afectados?
¿Hay datos existentes en la BD que serían impactados?
Resumen ejecutivo para presentar al stakeholder antes de aprobar el requerimiento.
```

**N-04 — Criterios de aceptación Given/When/Then**
```
A partir de esta descripción funcional:
[pega la descripción]

Genera criterios de aceptación en formato Gherkin (Given/When/Then).
Incluye:
- Escenario 1: flujo principal exitoso
- Escenario 2: validación de error más común
- Escenario 3: caso borde relevante para el negocio
- Escenario 4: [si aplica] integración con otro módulo

Cada criterio debe ser específico y verificable (sin ambigüedad).
```

**N-05 — Comparación de requerimiento vs implementación actual**
```
Descripción del requerimiento deseado:
[pega el requerimiento]

Lee el código del módulo en [ruta/] y compara:
1. ¿Qué parte del requerimiento ya está implementada?
2. ¿Qué es completamente nuevo?
3. ¿Hay comportamientos actuales que el requerimiento cambiaría?
4. ¿Qué reglas de negocio actuales colisionan con el nuevo requerimiento?
Resumen para presentar a desarrollo con claridad sobre el alcance real del cambio.
```

**N-06 — Glosario del dominio**
```
Lee los documentos de requerimiento en /docs/requerimientos/ y el código en /src/Domain/.
Genera un glosario del dominio con:
- Término: nombre exacto usado en el sistema
- Definición de negocio: qué significa para el negocio
- Definición técnica: cómo está representado en el código
- Sinónimos: términos equivalentes que se usan en documentos anteriores
- Contexto: en qué módulos o flujos aparece
```

**N-07 — Análisis de impacto de cambio regulatorio**
```
Se ha identificado el siguiente cambio regulatorio o de política:
[describe el cambio]

Lee la documentación funcional en /docs/ y el código en /src/.
Analiza:
1. ¿Qué módulos o flujos del sistema se ven afectados?
2. ¿Hay datos almacenados que no cumplen la nueva regulación?
3. ¿Hay interfaces de usuario o reportes que deben cambiar?
4. ¿Cuál es el esfuerzo estimado de adaptación (alto/medio/bajo) para cada área?
Resumen ejecutivo para decisión del management.
```

**N-08 — Redacción de épica desde visión de negocio**
```
Visión de negocio para la nueva capacidad:
[pega la visión del stakeholder]

Genera una épica para Azure DevOps con:
- Título descriptivo del objetivo de negocio
- Descripción: contexto, problema que resuelve, valor para el negocio
- KPIs de éxito: ¿cómo sabremos que la épica cumplió su objetivo?
- Features principales que la componen (lista de funcionalidades de alto nivel)
- Dependencias con otras épicas o sistemas externos
- Restricciones y supuestos de negocio
- Criterios de aceptación de la épica completa
```

---

## Prompts de gestión de proyectos

**PM-01 — Generar PBIs desde requerimiento funcional**
```
Documento de requerimiento funcional:
[pega el documento]

Genera los PBIs para Azure DevOps con este formato:
**Título:** [Verbo] [Objeto] [Contexto]
**Como** [rol] **quiero** [acción] **para** [beneficio medible]
**Criterios de aceptación:** Given/When/Then (mínimo 3)
**Módulos impactados:** [lista]
**Dependencias de PBIs:** [si aplica]
**Story Points estimados:** [con justificación breve]

Al final: diagrama de dependencias entre PBIs en Mermaid.
```

**PM-02 — Verificar Definition of Ready**
```
Estos PBIs entran al sprint:
[lista de PBIs con su contenido]

Para cada uno, verifica la DoR:
- [ ] Título descriptivo
- [ ] Descripción en formato Como/Quiero/Para
- [ ] Mínimo 3 criterios de aceptación Given/When/Then
- [ ] Story Points estimados
- [ ] Mockups adjuntos si es UI
- [ ] Dependencias identificadas
- [ ] Módulos técnicos indicados
- [ ] Estimación de esfuerzo QA
- [ ] Aprobado por negocio

Resultado: LISTO / NECESITA AJUSTES (lista específica de qué falta)
```

**PM-03 — Reporte de estado de sprint**
```
Aquí está el estado actual del board del sprint:
[pega el contenido del board o copia de las tasks]

Genera un reporte de estado con:
1. Resumen ejecutivo (3 líneas para management)
2. Progreso: completado / en progreso / pendiente / bloqueado (con porcentajes)
3. Riesgos activos: impedimentos y su impacto en la entrega
4. Comparación con el sprint goal: ¿se está cumpliendo?
5. Proyección de cierre: ¿qué llegará al sprint review y qué no?
6. Acciones necesarias para el PM esta semana
```

**PM-04 — Identificación de dependencias y riesgos**
```
Aquí están los PBIs del próximo sprint:
[lista de PBIs con descripción]

Identifica:
1. Dependencias técnicas entre PBIs (A no puede empezar hasta que B termine)
2. Dependencias de equipos (dev necesita algo de infra, QA necesita ambientes)
3. Dependencias externas (APIs de terceros, aprobaciones, licencias)
4. Riesgos técnicos que podrían impactar la entrega
5. Orden recomendado de trabajo para minimizar bloqueos
Genera el diagrama de dependencias en Mermaid.
```

**PM-05 — Estimación de esfuerzo**
```
PBIs para estimar en el sprint planning:
[lista de PBIs]

PBIs similares completados anteriormente (referencia):
[ejemplos de PBIs pasados con sus SP reales]

Para cada PBI nuevo, sugiere:
- Story Points (escala Fibonacci: 1, 2, 3, 5, 8, 13)
- Justificación de la estimación (comparación con referencia)
- Factores de riesgo que podrían incrementar el esfuerzo
- Esfuerzo estimado de QA en horas
```

**PM-06 — Agenda y actas de ceremonias**
```
Genera la agenda para el [sprint planning / retrospectiva / sprint review] del sprint [número].

Para sprint planning: incluir review de DoR, capacidad del equipo, selección de PBIs.
Para retrospectiva: incluir review de qué salió bien, qué mejorar y compromisos.
Para sprint review: incluir demo de PBIs completados, feedback de stakeholders, actualización del backlog.

Al terminar la reunión: convierte las notas [pega las notas] en un acta estructurada con:
- Decisiones tomadas
- Action items con dueño y fecha
- Compromisos del equipo
```

**PM-07 — Análisis de velocidad del equipo**
```
Aquí está el historial de sprints:
[sprint | PBIs planificados | SP planificados | SP completados | PBIs sin completar]

Analiza:
1. Velocidad promedio del equipo (SP por sprint)
2. ¿Hay tendencia de sobre o subestimación sistemática?
3. ¿Hay sprints con baja velocidad? ¿Qué los causó?
4. Proyección realista para los próximos 3 sprints
5. Recomendaciones para mejorar la predictibilidad
```

**PM-08 — Detección de scope creep**
```
Aquí están los criterios de aceptación originales del PBI #[número]:
[criterios originales]

Y aquí está lo que el equipo de desarrollo implementó:
[descripción o código de lo implementado]

Compara y detecta:
1. ¿Hay funcionalidad implementada que no estaba en los criterios originales?
2. ¿Hay criterios originales no implementados?
3. ¿Se hicieron supuestos en la implementación que deberían haber sido validados?
4. ¿Hay impacto en la estimación original del sprint?
```

---

## Prompts de documentación técnica

**DOC-01 — ADR (Architecture Decision Record)**
```
Decisión a documentar: [descripción].
Lee el contexto en [ruta/archivos relevantes].
Genera ADR con:
## ADR-[número]: [Título]
**Estado:** Propuesto / Aceptado / Deprecado | **Fecha:** [fecha]
**Contexto:** ¿Por qué fue necesaria esta decisión?
**Decisión:** ¿Qué se decidió?
**Opciones consideradas:** tabla con pros/contras
**Consecuencias:** qué se vuelve más fácil/difícil
**Referencias:** archivos de código relevantes
```

**DOC-02 — Documentación de arquitectura**
```
Lee /cloudformation/ y /src/.
Genera documentación de arquitectura con:
1. Descripción del sistema y su propósito
2. Diagrama de componentes en Mermaid (servicios, BD, integraciones)
3. Flujos principales de datos
4. Stacks de CloudFormation y qué recursos crean
5. Integraciones externas y sus contratos
6. Consideraciones de seguridad y resiliencia
7. SLAs y requisitos de disponibilidad
```

**DOC-03 — Changelog desde commits**
```
Historial de commits entre [tag anterior] y [tag nuevo]:
[pega el git log]

Genera CHANGELOG.md con:
## [versión] — [fecha]
### Breaking Changes (si hay)
### Nuevas funcionalidades
### Corrección de bugs
### Mejoras de infraestructura (CloudFormation)
### Dependencias actualizadas
```

**DOC-04 — Runbook de base de datos**
```
Lee los stacks RDS en /cloudformation/ y las migraciones en /src/Infrastructure/Migrations/.
Genera runbook de BD con:
1. Descripción de la instancia RDS (tipo, versión, configuración)
2. Procedimiento de backup manual
3. Procedimiento de restore desde snapshot
4. Procedimiento para aplicar una migración en producción (con checklist previo)
5. Procedimiento de rollback de migración
6. Qué hacer si la conexión desde la app falla
7. Métricas clave a monitorear (connections, CPU, storage, latencia)
```

**DOC-05 — Documentación funcional desde código**
```
Lee el módulo en [ruta/] y documenta para el equipo de negocio:
1. ¿Qué hace este módulo en términos de negocio (sin jerga técnica)?
2. ¿Quién lo usa y cómo?
3. ¿Qué reglas de negocio implementa? (extraídas del código)
4. ¿Qué validaciones aplica?
5. ¿Qué integraciones tiene con otros módulos?
Formato: Markdown claro para Confluence, sin términos técnicos innecesarios.
```

---

## Checklist de adopción empresarial

### Fase 0 — Preparación

**Governance**
- [ ] Política de uso aceptable aprobada por seguridad y legal
- [ ] Definido qué sistemas se conectan vía MCP y cuáles no
- [ ] Proceso de aprobación para nuevos MCP documentado
- [ ] Validado que no hay datos de clientes identificables en los flujos de Claude
- [ ] `settings.json` base con restricciones de seguridad preparado

**Configuración base**
- [ ] Repositorio central de CLAUDE.md templates por equipo
- [ ] Templates de CLAUDE.md por stack definidos y revisados
- [ ] Estructura de `.claude/skills/` definida por equipo
- [ ] Skills base creadas para los flujos más críticos de cada equipo

---

### Fase 1 — Arranque (semanas 1–2)

**Desarrollo**
- [ ] CLAUDE.md en todos los repositorios .NET y Vue.js
- [ ] Skill `review-pr-dotnet` activa y probada
- [ ] Primera revisión de PR completada
- [ ] Skill `review-pr-vue` activa

**Infraestructura / BD / DevOps**
- [ ] CLAUDE.md de infraestructura en repositorios CloudFormation y K8s
- [ ] Skill `review-cloudformation` activa con checklist del equipo
- [ ] Skill `review-migracion-bd` activa y validada por el DBA
- [ ] Primer análisis de pipeline Azure DevOps completado

**Seguridad**
- [ ] Primer análisis de findings SonarCloud con Claude completado
- [ ] Primer análisis Snyk completado
- [ ] Skill `analizar-sonarcloud` activa

**Calidad (QA)**
- [ ] CLAUDE.md de QA creado con formato de Excel y convenciones del equipo
- [ ] Skill `generar-casos-prueba` activa
- [ ] Primeros casos generados desde un PBI real y validados por el QA Lead
- [ ] Formato Excel confirmado como compatible con el proceso de Test Plans

**Negocio**
- [ ] CLAUDE.md del equipo de negocio creado
- [ ] Skill `estructurar-requerimiento` activa
- [ ] Primer requerimiento estructurado con Claude y revisado por analista senior

**Gestión de proyectos**
- [ ] CLAUDE.md del equipo de PM creado con formato de PBI estándar
- [ ] Skill `generar-pbis` activa
- [ ] Skill `verificar-dor` activa
- [ ] Primeros PBIs generados desde notas de reunión revisados por PM senior

---

### Fase 2 — Integración (mes 1–2)

**Flujos operativos**
- [ ] Revisión de PR con Claude como paso estándar del proceso de desarrollo
- [ ] Revisión de stacks CloudFormation antes de cada deploy a staging
- [ ] Revisión de migraciones BD antes de aplicar en staging
- [ ] Casos de prueba para todos los PBIs del sprint generados con asistencia de Claude
- [ ] Verificación de DoR de PBIs hecha con la skill `verificar-dor`

**Documentación**
- [ ] Runbooks operacionales generados para los 3 servicios más críticos
- [ ] Documentación de al menos 5 stacks CloudFormation generada desde el código
- [ ] Glosario del dominio generado y publicado en Confluence

---

### Fase 3 — Automatización (mes 2–3)

**MCP conectado**
- [ ] MCP GitHub/Azure DevOps (lectura de PRs, PBIs, Test Plans)
- [ ] MCP AWS CloudWatch (lectura de logs en non-prod)
- [ ] MCP SonarCloud / Snyk (lectura de findings)

**Skills avanzadas**
- [ ] Skill `postmortem` usada en el último incidente
- [ ] Skill `reporte-sprint` activa y usada por el PM
- [ ] Skills distribuidas en repositorio central y en uso por todos los equipos

**CI/CD**
- [ ] Revisión de CloudFormation con cfn-lint integrada en el pipeline
- [ ] Análisis de seguridad (Snyk + SonarCloud) bloqueante en el pipeline

---

### Fase 4 — Madurez (mes 3+)

- [ ] Métricas de impacto medidas: tiempo de PR, tiempo de incidente, velocidad de QA
- [ ] Proceso de onboarding actualizado para incluir Claude Code desde el día 1
- [ ] Canal interno activo para compartir prompts y mejores prácticas
- [ ] Revisión trimestral de CLAUDE.md y skills planificada
- [ ] ROI documentado para justificar inversión ante management

---

<!--
  ╔════════════════════════════════════════╗
  ║  PARTE 2 — ONE-PAGER CONDENSADO       ║
  ╚════════════════════════════════════════╝
-->

## Parte 2 — One-pager condensado

### [TITULAR]
**Claude Code para Ingeniería de Software — Guía Empresarial**
*.NET · Vue.js · AWS · CloudFormation · Azure DevOps · DevSecOps*
Para todos los equipos: desarrollo, infraestructura, BD, DevOps, seguridad, QA, negocio y gestión.

---

### [BLOQUE A — IMPACTO POR EQUIPO]

| Equipo | Antes | Con Claude Code |
|--------|-------|----------------|
| Desarrollo | PR reviews variables | Análisis consistente + reporte |
| Infra / BD | Docs CloudFormation post hoc | Generadas desde templates reales |
| DevOps | Diagnóstico de pipelines manual | Análisis + fix en minutos |
| Seguridad | Findings revisados uno a uno | Priorizados por riesgo real |
| QA | Casos escritos manualmente | Generados desde criterios del PBI |
| Negocio | Reqs informales | Estructurados con criterios |
| Gestión | PBIs desde reuniones | PBIs estructurados + DoR verificada |

---

### [BLOQUE B — FLUJO POR EQUIPO]
```
DEV:      EXPLORAR → PLANIFICAR → EJECUTAR → VERIFICAR (tests)
INFRA/BD: LEER STACK → REVISAR → VALIDAR → DOCUMENTAR
QA:       LEER PBI → GENERAR CASOS → ESTRUCTURAR EXCEL → TEST PLAN
NEGOCIO:  NOTAS → ESTRUCTURAR → CRITERIOS → REVISAR IMPACTO
GESTIÓN:  NOTAS → PBIS → VERIFICAR DoR → SEGUIMIENTO
```

---

### [BLOQUE C — SKILLS POR EQUIPO]

| Equipo | Skills clave |
|--------|-------------|
| Desarrollo | `review-pr-dotnet`, `review-pr-vue`, `generar-tests-unitarios` |
| Infra | `review-cloudformation`, `review-k8s-manifest`, `documentar-stack-cfn` |
| BD | `review-migracion-bd`, `documentar-bd` |
| DevOps | `analizar-pipeline-azdo`, `postmortem`, `review-dockerfile` |
| Seguridad | `analizar-sonarcloud`, `analizar-snyk`, `revisar-iam-policies` |
| QA | `generar-casos-prueba`, `revisar-cobertura-pbi`, `generar-test-data` |
| Negocio | `estructurar-requerimiento`, `generar-criterios-aceptacion` |
| Gestión | `generar-pbis`, `verificar-dor`, `reporte-sprint` |

---

### [BLOQUE D — FLUJO QA EN DETALLE]
```
PBI en Azure DevOps
       ↓
[Analizar ambigüedades en PBI]
       ↓
[Generar casos de prueba con Claude]
       ↓
[Estructurar en Excel con el formato del equipo]
       ↓
[Subir a Azure DevOps Test Plans]
       ↓
[Identificar casos de regresión afectados]
```

---

### [BLOQUE E — CLAUDE.md: CADA EQUIPO TIENE EL SUYO]
- **Dev:** stack, convenciones, comandos, áreas sensibles
- **Infra/BD:** CloudFormation, naming, restricciones de prod, BD
- **DevOps:** pipelines, staging/prod, gestión de secretos
- **QA:** formato Excel, convenciones de casos, ambientes
- **Negocio:** formato de requerimiento, glosario, stakeholders
- **Gestión:** formato PBI, DoR/DoD, ceremonies

---

### [BLOQUE F — SEGURIDAD: 6 REGLAS]
- Secrets: variables de entorno / Secrets Manager, nunca en prompts
- MCP a producción: solo con scope restrictivo aprobado
- `bypassPermissions`: solo en contenedores CI/CD aislados
- Código generado: revisión humana antes del merge
- Datos de clientes: anonimizar antes de incluir en contexto de Claude
- CloudFormation prod: deploy solo vía pipeline con approval gate

---

### [BLOQUE G — ADOPCIÓN EN 4 FASES]
```
FASE 0        FASE 1           FASE 2          FASE 3/4
────────────────────────────────────────────────────────────────
Governance    CLAUDE.md en     Skills activas  MCP conectado
+ settings    todos los teams  + flujos        + CI/CD integrado
+ templates   + primeros usos  reales          + métricas ROI
```

---

<!--
  ╔══════════════════════════════════════╗
  ║  PARTE 3 — LAYOUT VISUAL DEL PÓSTER  ║
  ╚══════════════════════════════════════╝
-->

## Parte 3 — Layout visual del póster

### Estructura de la página (A2 horizontal o pantalla 4K)

```
┌────────────────────────────────────────────────────────────────────────────────────┐
│  [CABECERA — fondo oscuro, texto blanco, tipografía grande]                        │
│  Claude Code para Ingeniería de Software — Guía Empresarial                        │
│  .NET · Vue.js · AWS CloudFormation · Azure DevOps · DevSecOps                    │
└────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────┬──────────────────────────────┬───────────────────────────────┐
│  CAJA A             │  CAJA B                      │  CAJA C                       │
│  IMPACTO POR EQUIPO │  FLUJO POR EQUIPO            │  SKILLS POR EQUIPO            │
│  (tabla 3 col)      │  (5 pipelines cortos,        │  (tabla 3 col, por equipo)    │
│  Equipo|Antes|Ahora │   uno por equipo)            │                               │
└─────────────────────┴──────────────────────────────┴───────────────────────────────┘

┌────────────────────────────┬──────────────────────────────────────────────────────┐
│  CAJA D                    │  CAJA E (fondo azul claro)                           │
│  FLUJO QA EN DETALLE       │  PROMPTS LISTOS PARA COPIAR                          │
│  (diagrama vertical        │  1 prompt clave por equipo                           │
│   con flechas)             │  (fuente monospace, borde)                           │
└────────────────────────────┴──────────────────────────────────────────────────────┘

┌──────────────────┬───────────────────────────────┬───────────────────────────────┐
│  CAJA F          │  CAJA G                       │  CAJA H (fondo ámbar)         │
│  CLAUDE.md       │  ADOPCIÓN EN 4 FASES          │  SEGURIDAD EMPRESARIAL        │
│  POR EQUIPO      │  (timeline horizontal)        │  (6 reglas)                   │
│  (lista corta)   │                               │                               │
└──────────────────┴───────────────────────────────┴───────────────────────────────┘
```

### Paleta de colores

| Elemento | Color |
|----------|-------|
| Cabecera fondo | `#0F172A` (azul noche) |
| Cabecera texto | `#F8FAFC` |
| Fondo general | `#FFFFFF` |
| Cajas estándar | `#F8FAFC` (gris muy claro) |
| Prompts | `#EFF6FF` (azul claro) |
| Seguridad | `#FFFBEB` (ámbar claro) |
| Flechas/pipeline | `#2563EB` |
| Errores | `#DC2626` |
| OK / check | `#16A34A` |
| Bordes | `#E2E8F0` |

---

<!--
  ╔══════════════════════════════════════╗
  ║  PARTE 4 — GOBERNANZA EMPRESARIAL   ║
  ╚══════════════════════════════════════╝
-->

## Parte 4 — Gobernanza y uso seguro empresarial

### `settings.json` base de organización

```json
{
  "permissions": {
    "defaultMode": "default",
    "deny": [
      "Bash(rm -rf *)",
      "Bash(DROP *)",
      "Bash(git push --force*)",
      "Bash(kubectl delete namespace*)",
      "Bash(aws cloudformation delete-stack*)",
      "Edit(.env)",
      "Edit(*.pem)",
      "Edit(*.key)",
      "Edit(cloudformation/environments/prod/*)"
    ],
    "allow": [
      "Bash(dotnet build)",
      "Bash(dotnet test*)",
      "Bash(cfn-lint*)",
      "Bash(aws cloudformation validate-template*)",
      "Bash(kubectl get*)",
      "Bash(kubectl describe*)",
      "Bash(aws logs*)"
    ]
  }
}
```

### Política MCP por ambiente y sistema

| Sistema | Dev | Staging | Prod |
|---------|:---:|:-------:|:----:|
| GitHub / Azure DevOps (lectura) | ✓ | ✓ | ✓ |
| AWS CloudWatch Logs | ✓ | ✓ | Solo incidentes activos |
| AWS CloudFormation (lectura) | ✓ | ✓ | Solo lectura |
| SonarCloud / Snyk (lectura) | ✓ | ✓ | ✓ |
| Azure DevOps Test Plans (lectura) | ✓ | ✓ | ✓ |
| Azure DevOps Boards (lectura) | ✓ | ✓ | ✓ |
| RDS / DynamoDB | Solo schemas | Solo schemas | NO |
| AWS CloudFormation (escritura) | Solo vía pipeline | Solo vía pipeline | Solo vía pipeline |

### CLAUDE.md de organización

```markdown
# Políticas de Claude Code — [Empresa]

## Uso aceptable por equipo
- Desarrollo: revisión de código, generación de tests, análisis de incidentes, documentación
- Infraestructura/BD/DevOps: revisión de stacks, manifests, migraciones, pipelines, runbooks
- Seguridad: análisis de findings, correlación de alertas, revisión de IAM
- QA: generación de casos de prueba, análisis de regresión, test data
- Negocio: estructuración de requerimientos, criterios de aceptación, análisis de impacto
- Gestión: generación de PBIs, verificación DoR, reportes de sprint

## Restricciones transversales
- NO incluir datos personales de clientes en prompts (GDPR)
- NO incluir credenciales o tokens en prompts
- NO ejecutar cambios en producción directamente desde Claude Code
  (siempre vía pipeline Azure DevOps con approval gate)
- NO aplicar stacks de CloudFormation en prod desde local

## Sistemas MCP aprobados
- github-enterprise, azure-devops, sonarcloud, snyk
- aws-cloudwatch (non-prod), jira-cloud/linear
- Cualquier otro: requiere aprobación del Security Lead

## Revisión de outputs
- Código generado: revisión humana antes de merge a main
- Infraestructura (CloudFormation, K8s): revisión del Tech Lead de Infra
- Migraciones de BD: aprobación del DBA antes de aplicar en staging/prod
- PBIs generados: revisión del PM antes de publicar en Azure DevOps
- Casos de prueba: revisión del QA Lead antes de subir a Test Plans
```

### Métricas de impacto y ROI

| Equipo | Métrica | Cómo medir |
|--------|---------|-----------|
| Desarrollo | Tiempo promedio de revisión de PR | Tiempo entre apertura y aprobación |
| Infra | Tiempo de generación de documentación | Manual vs asistido por Claude |
| BD | Tiempo de revisión de migraciones | Tiempo antes/después |
| DevOps | Tiempo de resolución de incidentes | Time to resolution por severity |
| Seguridad | Tiempo de triage de vulnerabilidades | Findings procesados por hora |
| QA | Casos de prueba generados por PBI | Cantidad y tiempo empleado |
| Negocio | Tiempo de estructuración de requerimientos | Horas de reunión → doc entregado |
| Gestión | Tiempo de preparación de sprint planning | Horas de preparación del PM |

---

<!--
  ╔══════════════════════════════════════╗
  ║  PARTE 5 — CHECKLIST POR EQUIPO     ║
  ╚══════════════════════════════════════╝
-->

## Parte 5 — Checklist de adopción por equipo

### Engineering Manager / CTO
- [ ] Política de uso aceptable aprobada y comunicada
- [ ] `settings.json` centralizado distribuido a todos los equipos
- [ ] Lista de MCP aprobados publicada internamente
- [ ] Baseline de métricas pre-adopción establecida
- [ ] Canal interno de adopción creado (Slack/Teams)
- [ ] Plan de revisión de impacto a 30/60/90 días definido

### Tech Lead Desarrollo
- [ ] CLAUDE.md en todos los repos .NET y Vue.js, commiteado
- [ ] Skills `review-pr-dotnet` y `review-pr-vue` activas y probadas
- [ ] Flujo de revisión de PR con Claude documentado en el proceso del equipo
- [ ] Primera sesión de generación de documentación de API completada
- [ ] Criterio de cuándo usar Claude y cuándo no definido con el equipo

### Tech Lead Infraestructura / BD / DevOps
- [ ] CLAUDE.md de infra en repos de CloudFormation y K8s
- [ ] Skill `review-cloudformation` activa con checklist de seguridad del equipo
- [ ] Skill `review-k8s-manifest` activa
- [ ] Skill `review-migracion-bd` activa y validada por DBA
- [ ] Restricción de acceso a prod configurada en `settings.json`
- [ ] Primer pipeline de Azure DevOps analizado y optimizado con Claude

### QA Lead
- [ ] CLAUDE.md de QA con formato de Excel y convenciones de Test Plan
- [ ] Skill `generar-casos-prueba` activa con el formato correcto del equipo
- [ ] Output de la skill validado contra el proceso de carga en Azure DevOps Test Plans
- [ ] Criterio para casos de regresión definido y documentado en la skill
- [ ] Skill `generar-test-data` activa
- [ ] Proceso de revisión del QA Lead sobre casos generados por Claude establecido

### Analista de Negocio Senior
- [ ] CLAUDE.md del equipo de negocio con formatos y glosario base
- [ ] Skill `estructurar-requerimiento` activa
- [ ] Skill `generar-criterios-aceptacion` activa
- [ ] Primer requerimiento estructurado con Claude revisado y aprobado
- [ ] Criterio para qué información del sistema puede consultar el equipo de negocio

### Project Manager Senior
- [ ] CLAUDE.md de PM con formato de PBI estándar del equipo
- [ ] Skill `generar-pbis` activa con el formato de Azure DevOps del proyecto
- [ ] Skill `verificar-dor` activa con la DoR actual del equipo
- [ ] Skill `reporte-sprint` activa
- [ ] Primeros PBIs generados con Claude revisados antes de publicar en Azure DevOps
- [ ] Proceso de revisión humana de PBIs antes de entrada al backlog establecido

### Security Lead
- [ ] Políticas de MCP y acceso a datos definidas y aprobadas
- [ ] Skill `analizar-sonarcloud` activa y validada contra findings reales
- [ ] Skill `analizar-snyk` activa para .NET y Vue.js
- [ ] Skill `revisar-iam-policies` activa para CloudFormation
- [ ] Proceso de triage de vulnerabilidades con Claude integrado en el sprint
- [ ] Validado que ningún dato sensible de clientes llega a Claude en el uso habitual

---

*Claude Code — Guía Empresarial de Ingeniería v2.0*
*Stack: .NET · Vue.js · AWS · CloudFormation · EKS · Azure DevOps · DevSecOps*
*Equipos: Desarrollo · Infraestructura/BD/DevOps · Seguridad · Calidad · Negocio · Gestión*
*Generado con Claude Code Sonnet 4.6 — Marzo 2026*

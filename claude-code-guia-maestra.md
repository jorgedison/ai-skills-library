---
title: "Claude Code: Guía Maestra Completa"
subtitle: "De asistente de chat a entorno operativo de IA"
version: "1.0"
date: "2026-03"
author: "Generado con Claude Code Sonnet 4.6"
formats:
  - README
  - Infografía
  - Presentación ejecutiva
  - Guía interna de equipos
audience:
  - Desarrolladores
  - DevOps / SRE
  - Product Managers
  - Líderes técnicos
  - Analistas
---

> **Nota de vigencia:** esta guía se conserva como referencia específica de Claude Code. Para el uso homologado actual con Claude Code y Codex, usar `guia-maestra-agentes-ia.md` y `guia-empresarial-agentes-ia.md`.

<!--
=============================================================
  MAPA DE CONTENIDO — GUÍA DE USO SEGÚN FORMATO DE SALIDA
=============================================================

  README (GitHub):
    → Secciones 1, 2, 4, 6 + Elementos A, B, C, E

  INFOGRAFÍA (one-pager):
    → Parte 2: Bloques condensados 1–12
    → Parte 3: Layout visual

  PRESENTACIÓN EJECUTIVA:
    → Sección 1 (por qué cambia todo)
    → Sección 3 (flujo de trabajo)
    → Elemento D (casos por perfil)
    → Elemento E (matriz de decisión)
    → Parte 4 (adopción empresarial)

  GUÍA INTERNA DE EQUIPOS:
    → Secciones 4, 5, 6, 7, 8, 9
    → Elementos A, B, C, F
    → Parte 4 (gobernanza y onboarding)

=============================================================
-->

---

# Claude Code: Guía Maestra Completa
## De asistente de chat a entorno operativo de IA

> **Léela en 10 minutos. Úsala todos los días.**
> Esta guía cubre conceptos, flujo de trabajo, comandos, skills, MCP, prompting y casos de uso reales.
> Sirve como referencia rápida, material de onboarding y base para infografía o presentación.

---

## Índice

1. [Por qué Claude Code cambia la forma de trabajar](#1-por-qué-claude-code-cambia-la-forma-de-trabajar)
2. [Qué puede hacer Claude Code](#2-qué-puede-hacer-claude-code)
3. [Flujo de trabajo recomendado](#3-flujo-de-trabajo-recomendado)
4. [Cómo empezar](#4-cómo-empezar)
5. [Conectar herramientas y ecosistema (MCP)](#5-conectar-herramientas-y-ecosistema-mcp)
6. [Comandos esenciales](#6-comandos-esenciales)
7. [Skills y memoria de proyecto](#7-skills-y-memoria-de-proyecto)
8. [Técnicas de prompting efectivas](#8-técnicas-de-prompting-efectivas)
9. [Recursos y siguientes pasos](#9-recursos-y-siguientes-pasos)
- [A. Top 10 errores comunes](#a-top-10-errores-comunes)
- [B. Top 10 mejores prácticas](#b-top-10-mejores-prácticas)
- [C. 5 prompts listos para copiar](#c-5-prompts-listos-para-copiar-y-pegar)
- [D. 3 casos reales por perfil](#d-3-casos-reales-por-perfil)
- [E. Matriz: chat vs Claude Code](#e-matriz-cuándo-usar-chat-normal-vs-claude-code)
- [F. Checklist de uso seguro](#f-checklist-de-uso-seguro-en-entornos-empresariales)
- [Parte 2: Versión one-pager](#parte-2--versión-condensada-para-infografía-one-pager)
- [Parte 3: Layout visual](#parte-3--propuesta-de-layout-visual)
- [Parte 4: Adopción empresarial](#parte-4--recomendaciones-para-entorno-empresarial)

---

<!--
  ╔══════════════════════════════════════════════╗
  ║  PARTE 1 — GUÍA COMPLETA EN MARKDOWN        ║
  ║  Uso: README · Guía interna · Presentación  ║
  ╚══════════════════════════════════════════════╝
-->

## 1. Por qué Claude Code cambia la forma de trabajar

<!-- USO: Slide de apertura en presentación ejecutiva · Sección intro en README -->

### El cambio fundamental

Un chat de IA tradicional responde preguntas. Claude Code ejecuta trabajo.

La diferencia no es de grado — es de categoría:

| Dimensión       | Chat tradicional              | Claude Code                        |
|-----------------|-------------------------------|------------------------------------|
| Acceso al código | Pegas fragmentos             | Lee el repositorio completo        |
| Persistencia    | Ninguna entre sesiones        | CLAUDE.md + memoria automática     |
| Ejecución       | No puede                      | Corre comandos reales en tu shell  |
| Contexto        | Lo que cabe en el mensaje     | Todo el proyecto activo            |
| Herramientas    | Ninguna nativa                | Sistema de archivos, terminal, MCP |
| Alcance         | Conversación                  | Flujo de trabajo completo          |
| Verificación    | Tú validas                    | Puede correr tests y verificar     |
| Escala          | Una tarea                     | Múltiples subagentes en paralelo   |

### Qué habilita Claude Code en la práctica

- **Operar sobre tu base de código real**, no sobre fragmentos copiados
- **Mantener contexto del proyecto** entre sesiones sin reexplicar cada vez
- **Ejecutar flujos completos**: analizar → planificar → implementar → testear → documentar
- **Conectar con tus sistemas** (GitHub, bases de datos, Jira, Slack) vía MCP
- **Automatizar acciones repetitivas** con hooks que se disparan en cada cambio
- **Delegar subtareas** a subagentes especializados que trabajan en paralelo

---

## 2. Qué puede hacer Claude Code

<!-- USO: Slide de capacidades · Sección técnica en README -->

### Sistema de archivos
- Leer cualquier archivo del proyecto (`Read`, `Glob`)
- Buscar contenido en miles de archivos (`Grep`)
- Crear y editar archivos con diffs precisos (`Write`, `Edit`)
- Navegar la estructura del proyecto sin instrucciones explícitas

### Ejecución de comandos
- Correr comandos de shell directamente (`Bash`)
- Ejecutar tests, builds, linters, scripts
- Encadenar comandos con `&&`, `||`, pipes
- Lanzar procesos en segundo plano (`Ctrl+B`)

### Análisis de código
- Leer y comprender repositorios completos
- Identificar patrones, deuda técnica, dependencias
- Generar diagramas de flujo y explicaciones
- Sugerir refactorizaciones con contexto real

### Automatización y herramientas
- Ejecutar acciones en el navegador (Chrome nativo)
- Hacer peticiones HTTP (`WebFetch`)
- Buscar en la web (`WebSearch`)
- Conectar con APIs externas vía MCP

### Paralelización y subagentes
- Lanzar múltiples agentes especializados en paralelo
- Delegar búsqueda (`Explore`), planificación (`Plan`), ejecución (`General-purpose`)
- Cada subagente tiene su propio contexto aislado
- Coordinación automática de resultados

### Contexto amplio
- Mantiene el estado del proyecto activo durante toda la sesión
- Carga instrucciones persistentes desde `CLAUDE.md`
- Recuerda patrones aprendidos vía memoria automática
- Soporta múltiples directorios de trabajo simultáneos

---

## 3. Flujo de trabajo recomendado

<!-- USO: Slide central en presentación · Diagrama de flujo en infografía -->

### El ciclo de 6 pasos

```
INVESTIGAR → PLANIFICAR → EJECUTAR → VALIDAR → ITERAR → ESCALAR
```

**1. Investigar**
- Deja que Claude lea el código relevante antes de proponer nada
- Usa Plan Mode (`Shift+Tab`) para exploración de solo lectura
- Pide un resumen del estado actual antes de cualquier cambio

**2. Planificar**
- Solicita siempre un plan explícito antes de ejecutar
- Revisa el plan en tu editor (`Ctrl+G`) antes de aprobarlo
- Identifica dependencias y riesgos en el plan

**3. Ejecutar**
- Aprueba los pasos del plan de forma incremental
- Usa permisos granulares para controlar el alcance
- Trabaja en incrementos verificables, no en cambios masivos

**4. Validar**
- Pide que corra tests después de cada cambio significativo
- Usa screenshots de Chrome para validar UI
- Verifica que los linters y builds pasan

**5. Iterar**
- Corrige errores en la misma sesión con contexto completo
- Usa `/rewind` si una rama de cambios va mal
- Mantén el contexto limpio con `/clear` entre tareas distintas

**6. Escalar**
- Lanza subagentes para tareas paralelas independientes
- Usa `/batch` para cambios masivos homogéneos
- Automatiza con hooks acciones que deben ocurrir siempre

### Ejemplos de flujo por tipo de trabajo

**Desarrollo (nueva feature)**
```
1. "Explora el módulo de autenticación y dime cómo funciona"
2. "Propón un plan para añadir OAuth sin tocar nada todavía"
3. [Revisar plan] → "Ejecuta los pasos 1 y 2"
4. "Corre los tests unitarios de auth"
5. "Corrige el error en el test de refresh token"
6. "Genera la documentación del nuevo endpoint"
```

**Documentación**
```
1. "Lista los endpoints en /src/api/ que no tienen documentar"
2. "Genera el archivo openapi.yml para esos endpoints"
3. "Verifica que el schema sea consistente con el código real"
```

**Análisis**
```
1. "Analiza la deuda técnica en /src/legacy/"
2. "Prioriza los 5 problemas más críticos por impacto y esfuerzo"
3. "Genera un plan de refactor para el primero"
```

---

## 4. Cómo empezar

<!-- USO: Guía de onboarding · Sección de instalación en README -->

### Prerrequisitos

- Node.js 18+ o sistema compatible (macOS, Linux, Windows)
- Cuenta en Anthropic Console o acceso empresarial (Bedrock, Vertex AI)
- Git instalado (recomendado)
- Terminal compatible con ANSI colors

### Instalación

```bash
# macOS / Linux
curl https://claude.sh | bash

# Homebrew (macOS)
brew install anthropic/claude-code/claude

# Windows (PowerShell)
irm https://claude.sh | iex

# npm (método alternativo)
npm install -g @anthropic-ai/claude-code
```

### Configuración inicial

```bash
# 1. Autenticación
claude auth login

# 2. Verificar estado
claude auth status

# 3. Iniciar en el directorio del proyecto
cd /tu/proyecto
claude

# 4. Generar CLAUDE.md inicial
/init
```

### Primeros pasos recomendados

1. Abre Claude Code en tu proyecto real (no en un directorio vacío)
2. Ejecuta `/init` para generar un CLAUDE.md base con contexto del proyecto
3. Prueba algo simple: `"¿Cuántos archivos TypeScript hay en /src?"`
4. Activa Plan Mode (`Shift+Tab`) y haz una pregunta de análisis
5. Aprueba o deniega tu primera acción de escritura para entender los permisos

### Errores comunes al inicio

| Error | Causa | Solución |
|-------|-------|----------|
| "No puede ejecutar comandos" | Permisos no aprobados | Aprueba el comando la primera vez |
| "No conoce mi proyecto" | Sin CLAUDE.md | Ejecuta `/init` |
| "Respuestas lentas y largas" | Contexto acumulado | Usa `/clear` entre tareas |
| "Cambios inesperados" | No usé Plan Mode | `Shift+Tab` antes de pedir cambios |
| "No recuerda de ayer" | Sin memoria configurada | Añade contexto en CLAUDE.md |

### Checklist de arranque rápido

- [ ] `claude --version` funciona
- [ ] Autenticación exitosa (`claude auth status`)
- [ ] CLAUDE.md creado con `/init` y revisado
- [ ] Primera sesión de Plan Mode completada
- [ ] Al menos un comando aprobado en permisos
- [ ] Ciclo completo: investigar → planificar → ejecutar completado

---

## 5. Conectar herramientas y ecosistema (MCP)

<!-- USO: Slide de ecosistema · Sección técnica en guía interna -->

### Qué es MCP

**Model Context Protocol** es el estándar abierto que permite a Claude conectarse con herramientas externas. En lugar de copiar y pegar datos de distintos sistemas, Claude los consulta directamente.

> MCP convierte a Claude Code en un hub operativo conectado a todo tu stack.

### Por qué importa

| Sin MCP | Con MCP |
|---------|---------|
| Solo archivos locales y shell | Lee issues, PRs, errores, dashboards |
| Copias y pegas datos manualmente | Claude consulta los sistemas en tiempo real |
| Contexto desconectado del proyecto real | Contexto integrado con tu stack completo |

### Tipos de herramientas conectables

| Categoría | Ejemplos |
|-----------|----------|
| Control de versiones | GitHub, GitLab, Bitbucket |
| Gestión de proyectos | Jira, Linear, Asana, Notion |
| Monitoreo y errores | Sentry, Datadog, PagerDuty |
| Bases de datos | PostgreSQL, MongoDB, SQLite |
| Comunicación | Slack, Gmail |
| Diseño | Figma |
| CI/CD | GitHub Actions, Jenkins |
| Búsqueda | Brave, Perplexity |

### Instalación

```bash
# Servidor HTTP (recomendado para remotos)
claude mcp add --transport http github https://api.githubcopilot.com/mcp/

# Servidor local (proceso stdio)
claude mcp add --transport stdio postgres -- npx @modelcontextprotocol/server-postgres

# Listar servidores configurados
claude mcp list

# Gestionar desde la sesión activa
/mcp
```

### Ámbitos de configuración

| Ámbito | Archivo | Uso |
|--------|---------|-----|
| `local` | `~/.claude.json` | Solo tu máquina |
| `project` | `.mcp.json` en el repo | Compartido con el equipo vía git |
| `user` | `~/.claude.json` | Todos tus proyectos |

### Riesgos y buenas prácticas

| Riesgo | Mitigación |
|--------|------------|
| Servidor MCP malicioso con acceso a sistemas | Usa solo servidores aprobados y verificados |
| Credenciales expuestas en `.mcp.json` | Usa variables de entorno: `${GITHUB_TOKEN}` |
| Cambios accidentales en producción | Conecta staging primero; producción con restricciones explícitas |
| Scope excesivo de herramientas | Revisa qué tools expone cada servidor antes de añadirlo |

---

## 6. Comandos esenciales

<!-- USO: Quick reference card · Tabla en infografía · Cheatsheet para equipos -->

### Comandos de sesión

| Comando | Propósito | Cuándo usarlo |
|---------|-----------|---------------|
| `/init` | Genera CLAUDE.md inicial | Primer uso en proyecto nuevo |
| `/clear` | Limpia el contexto | Entre tareas distintas |
| `/compact` | Comprime el historial | Sesiones largas |
| `/rewind` | Restaura estado anterior | Cuando un cambio salió mal |
| `/rename` | Nombra la sesión | Para retomar trabajo posterior |
| `/resume` | Retoma sesión por nombre/ID | Al volver a un trabajo anterior |
| `/continue` | Continúa la sesión más reciente | Inicio de jornada |
| `/memory` | Ver y editar CLAUDE.md y memoria | Revisar contexto persistente |

### Comandos de trabajo

| Comando | Propósito | Cuándo usarlo |
|---------|-----------|---------------|
| `/add-dir <ruta>` | Añade directorio de trabajo | Monorepos o multi-repo |
| `/mcp` | Gestiona servidores MCP | Autenticar y verificar conexiones |
| `/permissions` | Configura permisos | Controlar acceso al sistema |
| `/config` | Abre configuración | Ajustar modelo, modo, preferencias |
| `/model` | Cambia de modelo | Sonnet, Opus, Haiku |
| `/effort` | Ajusta profundidad de razonamiento | Tareas complejas que requieren más análisis |
| `/batch <instrucción>` | Cambios masivos en paralelo | Refactors o renombrados a escala |
| `/doctor` | Diagnóstico de problemas | Cuando algo no funciona |

### Skills disponibles por defecto

| Skill | Qué hace |
|-------|----------|
| `/simplify` | Revisa calidad del código cambiado |
| `/debug` | Diagnóstico de sesión con logs |
| `/loop 10m <prompt>` | Ejecuta un prompt cada 10 minutos |
| `/explain-code` | Explica código con analogías |
| `/claude-api` | Carga documentación de la API de Claude |

### Atajos de teclado esenciales

| Acción | Atajo |
|--------|-------|
| Enviar mensaje | `Enter` |
| Nueva línea | `Shift+Enter` |
| Cancelar acción | `Esc` |
| Abrir en editor externo | `Ctrl+G` |
| Tarea en segundo plano | `Ctrl+B` |
| Ciclar modos de permiso | `Shift+Tab` |
| Alternar razonamiento | `Alt+T` (Win/Linux) · `Cmd+T` (Mac) |
| Buscar en historial | `Ctrl+R` |
| Ver transcripción | `Ctrl+O` |
| Ver tareas activas | `Ctrl+T` |

### Modos de permiso

| Modo | Comportamiento | Cuándo usarlo |
|------|---------------|---------------|
| `default` | Pide permiso en primer uso | Uso normal diario |
| `acceptEdits` | Acepta automáticamente cambios en archivos | Cuando confías en el plan aprobado |
| `plan` | Solo lectura — sin efectos | Exploración y análisis |
| `dontAsk` | Deniega lo no aprobado previamente | Entornos sensibles |
| `bypassPermissions` | Sin restricciones | Solo entornos aislados y controlados |

---

## 7. Skills y memoria de proyecto

<!-- USO: Sección técnica en guía interna · Slide de personalización en presentación -->

### Qué son las skills

Las skills son plantillas de prompts reutilizables que Claude invoca automáticamente o que el usuario activa con `/nombre-skill`. Permiten estandarizar flujos de trabajo sin reescribirlos en cada sesión.

**Tipos:**
- **Reference** — Conocimiento que Claude aplica en contexto (convenciones de API, patrones)
- **Task** — Instrucciones paso a paso (deploy, commit, generate-docs)
- **Hybrid** — Combinación de conocimiento + acción

### Estructura de una skill

```
.claude/skills/
  review-pr/
    SKILL.md         ← definición de la skill
    context.md       ← archivos de apoyo (opcional)
```

```yaml
---
name: review-pr
description: Revisa un PR y genera un reporte de calidad de código
allowed-tools: Read, Grep, Glob, Bash
argument-hint: [número de PR]
---

Revisa el PR número $ARGUMENTS[0].
1. Lee todos los archivos cambiados
2. Identifica problemas de seguridad, rendimiento y legibilidad
3. Genera un reporte en formato tabla con severidad
4. Propón correcciones concretas para los 3 problemas más críticos
```

### CLAUDE.md — Memoria persistente del proyecto

CLAUDE.md es el archivo de instrucciones que Claude carga en cada sesión. Es la forma de dar a Claude contexto permanente sin tener que reexplicarlo cada vez.

**Ubicaciones y prioridad:**

| Nivel | Ruta | Uso |
|-------|------|-----|
| Sistema (admin) | `/etc/claude-code/CLAUDE.md` | Políticas empresariales |
| Proyecto | `./CLAUDE.md` o `./.claude/CLAUDE.md` | Reglas del equipo (en git) |
| Personal | `~/.claude/CLAUDE.md` | Preferencias personales |
| Subdirectorio | `./<dir>/CLAUDE.md` | Reglas específicas por módulo |

**Plantilla base de CLAUDE.md:**

```markdown
# [Nombre del proyecto]

## Stack técnico
- Backend: Node.js 20 + TypeScript
- Base de datos: PostgreSQL 15
- Tests: Jest + Supertest

## Convenciones
- Indentación: 2 espacios
- Nombres: camelCase en funciones, PascalCase en clases
- Commits: Conventional Commits (feat, fix, chore, docs...)
- No usar `any` en TypeScript

## Comandos frecuentes
- Tests: `npm run test`
- Build: `npm run build`
- Lint: `npm run lint`

## Áreas sensibles
- No modificar /src/legacy/ sin aprobación explícita
- No tocar .env ni archivos de credenciales
```

### Skills vs instrucciones ad hoc

| Situación | Usa skill | Usa instrucción directa |
|-----------|:---------:|:-----------------------:|
| Tarea que se repite frecuentemente | ✓ | |
| Proceso que el equipo debe estandarizar | ✓ | |
| Flujo con múltiples pasos estructurados | ✓ | |
| Pregunta única o exploración | | ✓ |
| Tarea que varía mucho cada vez | | ✓ |

---

## 8. Técnicas de prompting efectivas

<!-- USO: Sección operativa en guía interna · Slide de buenas prácticas -->

### Principios base

**Sé específico sobre el alcance**
```
❌  "Mejora el código de autenticación"
✓   "Revisa solo src/auth/login.ts y propón mejoras de seguridad
     sin cambiar la interfaz pública"
```

**Pide el plan antes de la ejecución**
```
✓   "Antes de hacer ningún cambio, muéstrame exactamente
     qué archivos vas a modificar y por qué"
```

**Proporciona contexto de verificación**
```
✓   "Después de hacer el cambio, corre `npm test`
     y dime si todos los tests pasan"
```

**Define el formato de salida**
```
✓   "Genera la respuesta en una tabla:
     Archivo | Problema | Severidad | Solución propuesta"
```

### Patrones por tipo de tarea

**Análisis**
```
"Lee [ruta] y responde solo estas preguntas:
1. ¿Cuáles son las 3 dependencias principales?
2. ¿Hay código sin tests? ¿Cuántos archivos?
3. ¿Qué convenciones de nomenclatura usa el proyecto?
No hagas ningún cambio todavía."
```

**Implementación controlada**
```
"Implementa [feature] en [ruta específica].
Restricciones:
- No cambies archivos fuera de /src/feature/
- Mantén la firma de las funciones existentes
- Usa el mismo patrón que en [ejemplo en el código]
- Al terminar, corre los tests de integración"
```

**Debugging**
```
"El error es: [mensaje exacto]
Contexto: ocurre cuando [condición].
Busca la causa raíz. No propongas soluciones todavía,
primero quiero entender qué está pasando."
```

**Refactoring**
```
"Quiero refactorizar [módulo].
Paso 1: Analiza y lista los problemas por prioridad.
Paso 2: Propón un plan en etapas.
Paso 3: Espera mi aprobación antes de implementar."
```

**Documentación**
```
"Genera documentación JSDoc para todas las funciones
públicas en /src/api/ que no tengan docstring.
No modifiques la lógica, solo añade comentarios."
```

### Cómo estructurar contexto en el prompt

- **Ruta exacta** del archivo o módulo relevante
- **Comportamiento actual** vs **comportamiento deseado**
- **Restricciones explícitas** (qué no debe tocar)
- **Criterio de éxito** (cómo sabremos que está bien)
- **Ejemplo** de código existente que sirva de referencia

### Cómo pedir validaciones

```
"Al terminar, verifica que:
- Los tests existentes siguen pasando
- No hay errores de TypeScript (tsc --noEmit)
- El linter no reporta warnings nuevos"
```

---

## 9. Recursos y siguientes pasos

<!-- USO: Slide de cierre en presentación · Sección final en README y guía interna -->

### Plan de madurez por niveles

| Nivel | Qué dominas | Resultado |
|-------|-------------|-----------|
| **Básico** | Instalación, primeras sesiones, Plan Mode | Usar Claude para tareas puntuales |
| **Intermedio** | CLAUDE.md, permisos, ciclo investigar-planificar-ejecutar | Integrar Claude en flujos reales de desarrollo |
| **Avanzado** | Skills, MCP, hooks, subagentes | Automatizar y estandarizar en el equipo |
| **Experto** | Políticas empresariales, CI/CD, agentes especializados | Claude como capa operativa de la organización |

### Quick wins para empezar hoy

| Plazo | Acción |
|-------|--------|
| Primeros 30 min | Instalar, autenticar, `/init`, primera pregunta en Plan Mode |
| Primer día | CLAUDE.md con stack y convenciones del proyecto |
| Primera semana | 3 flujos reales completados: debug, feature, documentación |
| Primer mes | 2–3 skills del equipo + GitHub o Jira conectado vía MCP |

### Checklist de adopción por equipo

- [ ] CLAUDE.md del proyecto en el repositorio y revisado por el equipo
- [ ] Convenciones de permisos documentadas en `settings.json`
- [ ] Al menos 2 skills del equipo creadas y documentadas
- [ ] Al menos un servidor MCP conectado al stack real del equipo
- [ ] Flujo documentado para los 3 casos de uso principales
- [ ] Criterio claro: qué tareas se delegan a Claude y cuáles no
- [ ] Revisión de seguridad completada (ver Checklist F)

### Recursos

| Recurso | URL |
|---------|-----|
| Documentación oficial | `https://code.claude.ai/docs` |
| MCP marketplace | `https://github.com/modelcontextprotocol/servers` |
| Reportar bugs | `https://github.com/anthropics/claude-code/issues` |
| Ayuda en sesión | `/help` |

---

<!--
  ╔══════════════════════════════════════════╗
  ║  ELEMENTOS EXTRA                        ║
  ║  Uso: Guía interna · README · Póster    ║
  ╚══════════════════════════════════════════╝
-->

## A. Top 10 errores comunes

<!-- USO: Caja de advertencia en infografía · Slide de "qué evitar" en presentación -->

1. **Acumular tareas distintas en la misma sesión.** El contexto se mezcla. Usa `/clear` entre tareas no relacionadas.

2. **No usar Plan Mode antes de cambios importantes.** Aprobar cambios sin ver el plan. Activa `Shift+Tab` o pide el plan explícitamente.

3. **CLAUDE.md vacío o inexistente.** Claude no sabe nada del proyecto entre sesiones. Ejecuta `/init` en cada proyecto nuevo.

4. **Corregir a Claude más de 3 veces sobre lo mismo.** Síntoma de contexto degradado. Inicia una nueva sesión con instrucciones más claras.

5. **Aprobar comandos de shell sin leerlos.** Algunos comandos pueden tener alcance más amplio del necesario. Lee siempre antes de aprobar.

6. **No definir criterio de éxito.** "Mejora esto" sin definir qué significa "mejor". Incluye siempre cómo vas a verificar el resultado.

7. **Usar `bypassPermissions` en proyectos activos.** Este modo elimina las salvaguardas. Solo en entornos completamente aislados.

8. **Conectar MCP a producción sin restricciones.** Un error en el prompt puede desencadenar acciones reales. Prueba en staging primero.

9. **Ignorar la memoria automática.** Si no revisas `/memory` ocasionalmente, puede acumular información desactualizada.

10. **Usar Claude Code como chat rápido.** Para preguntas simples sin contexto de proyecto, un chat normal es más rápido. Claude Code brilla cuando necesitas el repositorio real.

---

## B. Top 10 mejores prácticas

<!-- USO: Caja de recomendaciones en infografía · Slide de "mejores prácticas" -->

1. **CLAUDE.md bajo 200 líneas.** Lo que no cabe no se lee. Sé específico: reglas enterradas en texto largo se ignoran.

2. **Pide el plan antes de ejecutar.** *"Antes de hacer ningún cambio, explícame qué vas a modificar y por qué."*

3. **Plan Mode para exploración.** `Shift+Tab` es tu escudo. En modo read-only, Claude puede explorar sin riesgo.

4. **Nombra tus sesiones.** `/rename` permite retomar trabajo exactamente donde lo dejaste.

5. **Valida con criterios concretos.** Incluye siempre verificación: tests, linter, build, screenshot. No confíes solo en el output textual.

6. **Subagentes para trabajo paralelo.** 10 módulos para analizar → `/batch` los procesa en paralelo, no secuencialmente.

7. **Guarda permisos para comandos frecuentes.** Configura `settings.json` en el proyecto para evitar aprobaciones repetitivas en equipo.

8. **Skills en `.claude/skills/` para estandarizar.** Se comparten vía git. Una skill bien definida = proceso consistente en todo el equipo.

9. **Commit antes de cambios grandes.** Antes de aprobar un cambio extenso, asegúrate de tener el código en git para poder revertir.

10. **Cierra el loop siempre.** Cada tarea termina con verificación. Si Claude no corre los tests al final, la tarea no está completa.

---

## C. 5 prompts listos para copiar y pegar

<!-- USO: Caja destacada en infografía · Sección de referencia en guía interna -->

**Prompt 1 — Análisis inicial de proyecto**
```
Lee la estructura del proyecto y responde solo estas preguntas sin modificar nada:
1. ¿Cuál es el stack tecnológico principal?
2. ¿Dónde están los tests y qué cobertura aproximada hay?
3. ¿Hay patrones de arquitectura reconocibles?
4. ¿Cuáles son los 3 archivos más críticos del sistema?
5. ¿Hay deuda técnica evidente?
```

**Prompt 2 — Implementación controlada**
```
Implementa [descripción de la feature].
Restricciones:
- Solo modifica archivos en [ruta]
- Mantén las interfaces públicas existentes
- Usa el mismo estilo que el código actual
- Al terminar, corre [comando de tests]
- Si necesitas cambiar algo fuera del alcance, pregúntame primero
```

**Prompt 3 — Debug sistemático**
```
Tengo este error: [pega el error completo]
Contexto: ocurre cuando [describe la condición].
Proceso:
1. Busca la causa raíz sin proponer soluciones todavía
2. Explícame qué está fallando y por qué
3. Luego propón la solución más simple posible
4. No hagas ningún cambio hasta que yo apruebe el diagnóstico
```

**Prompt 4 — Revisión de código**
```
Revisa [archivo o módulo] y genera un reporte con este formato:

| Tipo | Descripción | Severidad | Línea |
|------|-------------|-----------|-------|

Tipos: Seguridad / Rendimiento / Legibilidad / Mantenibilidad
Severidad: Alta / Media / Baja
No hagas cambios. Solo el reporte.
```

**Prompt 5 — Documentación automática**
```
Genera documentación para todas las funciones públicas en [ruta] que no tengan docstring.
Formato: [JSDoc / TSDoc / docstring Python]
Reglas:
- No cambies la lógica, solo añade comentarios
- Usa el estilo de los docstrings existentes en el proyecto
- Incluye @param, @returns y un ejemplo de uso donde aplique
```

---

## D. 3 casos reales por perfil

<!-- USO: Slides de casos de uso en presentación ejecutiva · Sección de ejemplos en guía interna -->

### Desarrollador — Refactor de módulo legacy

**Situación:** Módulo de pagos con 5 años de antigüedad, sin tests, difícil de mantener.

```
1. Plan Mode → "Analiza /src/payments/ y dime qué hace cada función"
2. "Identifica las dependencias externas que tiene este módulo"
3. "Propón un plan de refactor en etapas sin romper la API externa"
4. [Aprobar plan] → "Implementa la etapa 1: extracción de constantes"
5. "Genera tests unitarios para las funciones que acabas de extraer"
6. "Corre los tests de integración para verificar que nada rompió"
```

**Resultado:** Refactor de 3 días reducido a medio día, con tests generados.

---

### DevOps / SRE — Análisis de incidente en producción

**Situación:** Latencia elevada en el servicio de pedidos, 4 horas de logs para revisar.

```
1. Conexión vía MCP a Datadog o Sentry
2. "Analiza los últimos 200 errores en el servicio orders-api"
3. "Agrupa por tipo de error y dime cuál es el patrón dominante"
4. "Busca en el código el módulo relacionado con [error encontrado]"
5. "Propón un hotfix mínimo para el problema raíz"
6. "Genera el runbook de este incidente para documentarlo"
```

**Resultado:** RCA en 20 minutos en lugar de 3 horas de revisión manual.

---

### Product Manager — Diseño a especificación técnica

**Situación:** Figma entregado, necesito un spec que los devs puedan implementar.

```
1. (Con MCP de Figma) → "Lee el frame 'Checkout v2' del archivo de Figma"
2. "Lista todos los componentes de UI y sus estados"
3. "Identifica qué datos necesita cada pantalla según el backend actual"
4. "Genera una spec técnica con: componentes, estados, endpoints, reglas de negocio"
5. "Identifica los 3 puntos de ambigüedad más importantes que debo resolver"
```

**Resultado:** Spec técnica en 30 minutos que normalmente tomaba 2 días de reuniones.

---

## E. Matriz: cuándo usar chat normal vs Claude Code

<!-- USO: Tabla de decisión en infografía · Slide comparativo en presentación -->

| Tarea | Chat normal | Claude Code |
|-------|:-----------:|:-----------:|
| Pregunta rápida sobre un concepto | ✓ | |
| Buscar información en internet | ✓ | ✓ |
| Explicar un fragmento de código copiado | ✓ | |
| Analizar un repositorio completo | | ✓ |
| Editar archivos reales del proyecto | | ✓ |
| Correr tests y ver si pasan | | ✓ |
| Implementar una feature nueva | | ✓ |
| Debug con acceso a logs reales | | ✓ |
| Generar documentación desde el código | | ✓ |
| Refactorizar múltiples archivos | | ✓ |
| Conectarse a GitHub / Jira / Sentry | | ✓ |
| Automatizar una tarea recurrente | | ✓ |
| Revisión de PR con acceso al código | | ✓ |
| Redactar un email o documento | ✓ | |
| Brainstorming de ideas de producto | ✓ | |
| Aprender sobre una tecnología nueva | ✓ | |

> **Regla general:** Si la tarea requiere acceso a archivos reales, ejecución de comandos o contexto del proyecto → Claude Code.
> Si es conversacional y no necesita el repositorio → chat normal es más rápido.

---

## F. Checklist de uso seguro en entornos empresariales

<!-- USO: Sección de seguridad en guía interna · Slide de gobernanza en presentación -->

### Acceso y credenciales
- [ ] Tokens y secrets nunca en CLAUDE.md ni en prompts directos
- [ ] Variables de entorno usadas para credenciales de MCP (`${GITHUB_TOKEN}`)
- [ ] `.mcp.json` con secrets añadido a `.gitignore`
- [ ] Acceso a sistemas de producción restringido o desactivado por defecto
- [ ] Revisión periódica de qué servidores MCP están activos

### Permisos y control
- [ ] Permisos configurados en `settings.json` del proyecto, no dejados al azar
- [ ] Comandos destructivos en lista de denegación: `rm -rf`, `DROP TABLE`, `git push --force`
- [ ] Archivos sensibles bloqueados para edición: `.env`, `credentials.json`, `*.pem`
- [ ] Hooks de validación configurados para cambios en archivos críticos
- [ ] `bypassPermissions` nunca activado en entornos compartidos

### Gobernanza
- [ ] CLAUDE.md con políticas de uso aceptable definidas
- [ ] Guía de qué sistemas puede y no puede conectar Claude
- [ ] Proceso definido para añadir nuevos servidores MCP
- [ ] Código generado por Claude revisado como cualquier PR humano
- [ ] Registro de sesiones activo para auditoría (si el plan lo permite)

### Calidad y validación
- [ ] Tests obligatorios antes de merge de código generado por Claude
- [ ] Revisión humana de cambios en componentes críticos de seguridad
- [ ] No usar Claude para modificar lógica de autenticación o criptografía sin revisión experta
- [ ] Verificación de que el output cumple los estándares de código del equipo

---

<!--
  ╔══════════════════════════════════════════╗
  ║  PARTE 2 — VERSIÓN CONDENSADA           ║
  ║  Uso: Infografía · Póster one-page      ║
  ╚══════════════════════════════════════════╝
-->

## Parte 2 — Versión condensada para infografía (one-pager)

> Esta sección contiene el contenido ya editado y comprimido para maquetar directamente como infografía o póster de una página. Cada bloque corresponde a una sección visual independiente.

---

### [BLOQUE 1 — TITULAR]

**Claude Code: Guía Maestra**
*De asistente de chat a entorno operativo de IA*
Referencia completa para desarrolladores, DevOps, PMs y líderes técnicos.

---

### [BLOQUE 2 — QUÉ LO HACE DIFERENTE]

```
CHAT NORMAL             →    CLAUDE CODE
───────────────────────────────────────────
Fragmentos copiados     →    Repositorio completo
Sin memoria             →    CLAUDE.md persistente
Sin herramientas        →    Shell + archivos + MCP + web
Una conversación        →    Flujo de trabajo completo
```

---

### [BLOQUE 3 — 6 CAPACIDADES CLAVE]

| # | Capacidad | Qué significa |
|---|-----------|---------------|
| 1 | Archivos | Lee, edita y crea en el repositorio real |
| 2 | Terminal | Ejecuta comandos, tests, builds, scripts |
| 3 | Contexto | Proyecto completo, persistente entre sesiones |
| 4 | Web | HTTP, búsqueda, automatización de navegador |
| 5 | Integraciones | GitHub, Jira, Sentry, DB vía MCP |
| 6 | Paralelo | Múltiples subagentes trabajando al mismo tiempo |

---

### [BLOQUE 4 — FLUJO DE TRABAJO]

```
INVESTIGAR  →  PLANIFICAR  →  EJECUTAR  →  VALIDAR  →  ITERAR  →  ESCALAR
(Plan Mode)    (ver plan)     (aprobar)     (tests)    (rewind)    (batch)
```

---

### [BLOQUE 5 — COMANDOS ESENCIALES]

| Comando | Para qué |
|---------|----------|
| `/init` | Genera CLAUDE.md inicial |
| `/clear` | Limpia contexto entre tareas |
| `/compact` | Comprime sesión larga |
| `/rewind` | Deshace y restaura estado |
| `Shift+Tab` | Cicla modos de permiso |
| `/batch` | Cambios masivos en paralelo |
| `/mcp` | Gestiona integraciones |
| `/memory` | Ver/editar memoria del proyecto |

---

### [BLOQUE 6 — MCP EN 4 LÍNEAS]

- **Qué es:** Protocolo estándar para conectar Claude con tus herramientas
- **Ejemplos:** GitHub, Jira, PostgreSQL, Sentry, Figma, Slack
- **Instalar:** `claude mcp add --transport http nombre url`
- **Regla de oro:** Secrets siempre en variables de entorno, nunca en texto

---

### [BLOQUE 7 — CLAUDE.md: 5 REGLAS]

1. Bajo 200 líneas — lo que no cabe, no se lee
2. Incluye stack, convenciones y comandos frecuentes
3. Define qué archivos NO debe tocar
4. Actualízalo cuando cambien las reglas del proyecto
5. En el repositorio — es la memoria compartida del equipo

---

### [BLOQUE 8 — 5 PROMPTS QUE SIEMPRE FUNCIONAN]

1. *"Antes de cambiar nada, explícame qué vas a modificar y por qué"*
2. *"Analiza [ruta] y responde solo estas preguntas: [lista]"*
3. *"Implementa [X] solo en [ruta]. Al terminar, corre los tests"*
4. *"El error es [X]. Busca la causa raíz. No propongas soluciones todavía"*
5. *"Genera un reporte de revisión en formato tabla. No hagas cambios"*

---

### [BLOQUE 9 — CUÁNDO USAR CADA UNO]

| Tarea | Chat | Claude Code |
|-------|:----:|:-----------:|
| Pregunta conceptual | ✓ | |
| Analizar repositorio | | ✓ |
| Editar archivos | | ✓ |
| Correr tests | | ✓ |
| Conectar con GitHub/Jira | | ✓ |
| Redactar documento | ✓ | |

---

### [BLOQUE 10 — ERRORES VS PRÁCTICAS]

```
EVITA                            HAZ ESTO
──────────────────────────────────────────────────
No usar Plan Mode           →    Shift+Tab siempre primero
CLAUDE.md vacío             →    /init en cada proyecto nuevo
Tareas mezcladas            →    /clear entre tareas distintas
Sin criterio de éxito       →    "Al terminar, corre los tests"
Aprobar sin leer            →    Lee todo lo que vas a aprobar
```

---

### [BLOQUE 11 — SEGURIDAD EN 6 PUNTOS]

- Secrets → siempre en variables de entorno, nunca en prompts
- `.mcp.json` con credenciales → en `.gitignore` siempre
- `bypassPermissions` → solo en entornos completamente aislados
- MCP a producción → solo con restricciones explícitas
- Código generado → revisión humana antes del merge
- Archivos `.env` → en lista de denegación de edición

---

### [BLOQUE 12 — PLAN DE ADOPCIÓN]

```
DÍA 1          SEMANA 1         MES 1              MES 3+
─────────────────────────────────────────────────────────────
Instalar       3 flujos         Skills del         MCP + Hooks
+ /init        reales           equipo             + Agentes
               completados      definidas          especializados
```

---

<!--
  ╔══════════════════════════════════════════╗
  ║  PARTE 3 — LAYOUT VISUAL               ║
  ║  Uso: Brief para diseñador de infografía║
  ╚══════════════════════════════════════════╝
-->

## Parte 3 — Propuesta de layout visual (one-page poster)

> Brief para diseñador. Define la estructura, jerarquía visual y especificaciones del póster.

### Estructura de la página

```
┌────────────────────────────────────────────────────────────────────┐
│  [CABECERA — tipografía grande, centrada]                          │
│  Claude Code: Guía Maestra                                         │
│  De asistente de chat a entorno operativo de IA                    │
└────────────────────────────────────────────────────────────────────┘

┌─────────────────┬─────────────────┬────────────────────────────────┐
│  CAJA A         │  CAJA B         │  PIPELINE (flecha horizontal)  │
│  Qué cambia     │  6 Capacidades  │  INVESTIGAR → PLANIFICAR →     │
│  Chat vs Claude │  (iconos + txt) │  EJECUTAR → VALIDAR →          │
│  (tabla 2 col)  │                 │  ITERAR → ESCALAR              │
└─────────────────┴─────────────────┴────────────────────────────────┘

┌───────────────────────────┬────────────────────────────────────────┐
│  COMANDOS ESENCIALES      │  5 PROMPTS PARA COPIAR                 │
│  (tabla compacta, 2 col)  │  (caja con fondo diferente)            │
│  /init  /clear  /compact  │  Fondo azul claro o gris suave         │
│  /rewind  /batch  /mcp    │  Fuente monospace                      │
│  Shift+Tab  Ctrl+G        │  Borde destacado                       │
└───────────────────────────┴────────────────────────────────────────┘

┌──────────────────┬───────────────────┬──────────────────────────────┐
│  MCP EN 30 SEG   │  CLAUDE.md REGLAS │  CUÁNDO USAR CADA UNO        │
│  4 bullets       │  5 reglas         │  Tabla 3 col, checkmarks     │
└──────────────────┴───────────────────┴──────────────────────────────┘

┌──────────────────────┬──────────────────┬────────────────────────────┐
│  TOP 5 ERRORES       │  TOP 5 PRÁCTICAS │  SEGURIDAD                 │
│  (lista, ✗ roja)     │  (lista, ✓ verde)│  (caja ámbar, 6 bullets)   │
└──────────────────────┴──────────────────┴────────────────────────────┘

┌────────────────────────────────────────────────────────────────────┐
│  PLAN DE ADOPCIÓN — timeline horizontal de 4 pasos                 │
│  DÍA 1 ───── SEMANA 1 ───── MES 1 ───── MES 3+                    │
└────────────────────────────────────────────────────────────────────┘
```

### Especificaciones tipográficas

| Elemento | Tamaño | Peso | Fuente |
|----------|--------|------|--------|
| Título principal | 28–32pt | Bold | Sans-serif (Inter, Helvetica) |
| Subtítulo | 14pt | Regular | Sans-serif |
| Títulos de sección | 11pt | Semibold | Sans-serif |
| Contenido de tablas | 8–9pt | Regular | Sans-serif |
| Código / comandos | 8pt | Regular | Monospace (Fira Code, Consolas) |
| Labels de pipeline | 10pt | Bold | Sans-serif |

### Especificaciones de color

| Elemento | Color sugerido |
|----------|---------------|
| Fondo general | Blanco `#FFFFFF` |
| Cabecera | Azul Anthropic `#D97706` o `#1D4ED8` |
| Pipeline | Azul primario con flechas grises |
| Caja de prompts | Azul claro `#EFF6FF` |
| Caja de seguridad | Ámbar suave `#FFFBEB` |
| Errores (texto) | Rojo `#DC2626` |
| Prácticas (texto) | Verde `#16A34A` |
| Bordes de tablas | Gris claro `#E5E7EB` |
| Texto cuerpo | Gris oscuro `#111827` |

### Elementos en tipografía grande (quick reference)
- El ciclo de 6 pasos del flujo de trabajo (pipeline)
- Los 5 prompts para copiar (caja con fondo diferente)
- Los comandos más usados: `/init`, `/clear`, `Shift+Tab`

### Márgenes
- Impresión A2/A3: 12mm todos los lados
- Digital / pantalla: 16px padding en cajas, 8px entre cajas

---

<!--
  ╔══════════════════════════════════════════════╗
  ║  PARTE 4 — ADOPCIÓN EMPRESARIAL             ║
  ║  Uso: Presentación ejecutiva · Guía interna ║
  ╚══════════════════════════════════════════════╝
-->

## Parte 4 — Recomendaciones para entorno empresarial

### Seguridad y control de acceso

**Gestión de credenciales**
- Toda credencial para MCP va en variables de entorno del sistema, nunca en archivos del repositorio
- Define un proceso de revisión antes de añadir nuevos servidores MCP
- En entornos regulados (HIPAA, PCI-DSS, SOC2): revisa qué datos ve cada servidor MCP antes de activarlo
- Usa `managed-mcp.json` para centralizar y controlar qué servidores puede usar la organización

**Control de permisos**
- Despliega `settings.json` base vía MDM o repositorio centralizado de configuración
- Lista de denegación explícita para comandos de alto riesgo: `rm -rf`, `DROP TABLE`, `git push --force`
- Bloquear edición de archivos sensibles: `.env`, `credentials.json`, `*.pem`, `*.key`
- Hooks de validación en cambios a archivos de configuración crítica

**Sandboxing**
- Equipos con acceso a datos de producción: activa sandbox de red con dominios permitidos explícitos
- Pipelines CI/CD: usa `bypassPermissions` solo en contenedores con red restringida y sin acceso a producción

---

### Gobernanza y políticas

**CLAUDE.md de organización** — Despliega a nivel de sistema en todos los equipos:

```markdown
# Políticas de Claude Code — [Empresa]

## Uso aceptable
- Para desarrollo, análisis y automatización técnica
- No compartas datos de clientes en prompts
- No uses Claude para modificar configuraciones de producción sin aprobación explícita

## Herramientas MCP permitidas
- Aprobados: github-internal, jira-cloud, sentry-prod (solo lectura)
- No permitidos: cualquiera fuera de managed-mcp.json

## Revisión de código
- Todo código generado requiere revisión humana antes de merge
- Componentes de autenticación y criptografía: revisión obligatoria del security team
```

**Proceso de onboarding de equipos**

| Fase | Contenido |
|------|-----------|
| Semana 1 | Capacitación: instalación, Plan Mode, permisos, CLAUDE.md (2 horas) |
| Semana 2 | Práctica guiada: tech lead acompaña los primeros 5 flujos reales |
| Mes 1 | Definir y documentar las 3 skills más útiles para el equipo |
| Mes 2 | Retrospectiva: qué funcionó, qué no, qué automatizar |

---

### Integración CI/CD

**GitHub Actions — Revisión automática de PRs**

```yaml
- name: Claude Code Review
  run: |
    claude -p "Revisa los archivos cambiados en este PR.
    Genera un reporte en formato tabla: Archivo | Problema | Severidad.
    No hagas ningún cambio."
  env:
    ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
```

**Casos de uso en pipelines:**
- Análisis automático de PRs con reporte como comentario
- Generación de changelog desde historial de commits
- Validación de documentación contra el código fuente
- Detección de patrones de deuda técnica en ramas

---

### Modelo de madurez organizacional

| Etapa | Indicadores | Siguiente acción |
|-------|-------------|------------------|
| **Exploración** | Uso individual, ad hoc | Definir CLAUDE.md base del equipo |
| **Adopción** | 3+ flujos documentados, equipo completo usa | Skills comunes + primer MCP |
| **Integración** | MCP conectado, hooks activos | Integrar en CI/CD |
| **Optimización** | Agentes especializados, métricas de uso | Políticas empresariales + auditoría |
| **Transformación** | Claude como capa operativa estándar | Expansión a otros equipos |

---

### Métricas para medir el impacto

| Métrica | Cómo medirla |
|---------|-------------|
| Tiempo de debug | Promedio: error reportado → PR de fix, antes y después |
| Velocidad de documentación | Páginas de docs generadas por sprint |
| Cobertura de tests | Antes/después en sprints con generación asistida |
| Tiempo de onboarding | Días hasta primer commit en nuevos miembros del equipo |
| Errores evitados | Issues detectados por Claude en review antes de llegar a producción |

---

*Claude Code — Guía Maestra v1.0 · Sonnet 4.6 · Marzo 2026*
*Para sugerencias y correcciones: `https://github.com/anthropics/claude-code/issues`*

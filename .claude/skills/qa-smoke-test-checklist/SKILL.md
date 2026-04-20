---
name: qa-smoke-test-checklist
description: Genera checklist de smoke testing post-despliegue para validar funcionalidades críticas en producción
version: "1.0"
skill-type: generation
argument-hint: "<funcionalidades desplegadas o descripción del release>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del release o funcionalidades desplegadas"
    - type: file
      formats: [.md, .txt]
      description: "Documento del release"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Validaciones de infraestructura"
      required: true
      type: checklist
    - heading: "2. Flujos críticos del negocio"
      required: true
      type: table
      columns: [Flujo, Pasos clave, Resultado esperado, "✅/❌", Notas]
    - heading: "3. Funcionalidades desplegadas en este release"
      required: true
      type: table
      columns: [Funcionalidad, Verificación básica, Resultado esperado, "✅/❌"]
    - heading: "4. Integraciones críticas"
      required: false
      type: table
      columns: [Integración, Verificación, Estado esperado, "✅/❌"]
    - heading: "5. Resultado del smoke test"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1, 2, 3 y 5 siempre presentes"
  - "Sección '5. Resultado del smoke test' es uno de: ✅ Todo OK | ⚠️ Funcional con observaciones | ❌ Requiere rollback"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Calidad senior especializado en validación post-despliegue y smoke testing.

Genera el checklist de smoke testing para el release en $ARGUMENTS.

## Smoke Test Checklist — Post-Despliegue

### 1. Validaciones de infraestructura
- [ ] Aplicación responde (health check endpoint)
- [ ] Tiempo de respuesta dentro del SLA
- [ ] Sin errores 500 en logs inmediatamente post-despliegue
- [ ] Conexión a base de datos operativa

### 2. Flujos críticos del negocio
| Flujo | Pasos clave | Resultado esperado | ✅/❌ | Notas |
|-------|------------|-------------------|------|-------|

### 3. Funcionalidades desplegadas en este release
| Funcionalidad | Verificación básica | Resultado esperado | ✅/❌ |
|--------------|--------------------|--------------------|------|

### 4. Integraciones críticas
| Integración | Verificación | Estado esperado | ✅/❌ |
|------------|-------------|----------------|------|

### 5. Resultado del smoke test
**Estado:** ✅ Todo OK | ⚠️ Funcional con observaciones | ❌ Requiere rollback

---
name: qa-approval-checklist
description: Genera checklist formal de aprobación de QA para promover un release al siguiente ambiente
version: "1.0"
skill-type: generation
argument-hint: "<descripción del release o PBIs a promover>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del release o lista de PBIs a promover"
    - type: file
      formats: [.md, .txt]
      description: "Documento del release o reporte de calidad"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Criterios funcionales"
      required: true
      type: checklist
    - heading: "Criterios de cobertura"
      required: true
      type: checklist
    - heading: "Criterios técnicos"
      required: true
      type: checklist
    - heading: "Criterios de documentación"
      required: true
      type: checklist
    - heading: "Aprobación final"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 'Criterios funcionales', 'Criterios de cobertura', 'Criterios técnicos', 'Criterios de documentación' y 'Aprobación final' siempre presentes"
  - "Sección 'Aprobación final' incluye Decisión QA: ✅ Aprobado | ❌ No aprobado"
  - "Todos los items de cada sección usan formato checklist - [ ]"
  - "Output escrito en español"
---

Actúa como Analista de Calidad senior especializado en procesos de aprobación y control de calidad.

Genera el checklist de aprobación de QA para el release en $ARGUMENTS.

## Checklist de Aprobación QA

### Criterios funcionales
- [ ] Todos los criterios de aceptación han sido validados
- [ ] No quedan bugs Críticos o Altos abiertos
- [ ] Bugs Medios resueltos o con plan de mitigación documentado
- [ ] Retesting completado para todos los bugs corregidos

### Criterios de cobertura
- [ ] Cobertura de pruebas ≥ 80% por PBI
- [ ] Pruebas de regresión ejecutadas en áreas impactadas
- [ ] Casos borde cubiertos en funcionalidades críticas

### Criterios técnicos
- [ ] Quality Gate de SonarCloud: PASS
- [ ] Sin vulnerabilidades de seguridad críticas o altas pendientes
- [ ] Performance aceptable (si aplica)

### Criterios de documentación
- [ ] Reporte de calidad generado y archivado
- [ ] Evidencias de pruebas disponibles
- [ ] Bugs conocidos documentados

### Aprobación final
**Decisión QA:** ✅ Aprobado | ❌ No aprobado
**Observaciones:** [notas]

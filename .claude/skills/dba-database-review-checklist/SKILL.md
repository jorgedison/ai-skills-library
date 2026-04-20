---
name: dba-database-review-checklist
description: Checklist completo de revisión DBA para un Pull Request con cambios en base de datos
version: "1.0"
skill-type: analysis
argument-hint: "<ruta a los archivos de migración y/o código con queries del PR>"
allowed-tools: [Read, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .sql, .md, .txt]
      description: "Archivos de migración y/o código con queries del PR"
    - type: text
      description: "Descripción inline de los cambios del PR con queries y migraciones"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "CHECKLIST DE REVISIÓN DBA"
      required: true
      type: checklist
    - heading: "RESULTADO FINAL"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 'CHECKLIST DE REVISIÓN DBA' y 'RESULTADO FINAL' siempre presentes"
  - "Checklist incluye 5 sub-secciones: A — Migraciones, B — Consultas, C — Índices, D — Seguridad y datos sensibles, E — Operación"
  - "Sección 'RESULTADO FINAL' incluye estado por sección (X/N OK) y VEREDICTO DBA: APROBADO / APROBADO CON CONDICIONES / RECHAZADO"
  - "Para cada ítem no conforme: descripción del problema y acción requerida antes del merge"
  - "Output escrito en español"
---

Actúa como DBA senior revisando un Pull Request antes del merge a main.

Revisa los archivos en $ARGUMENTS y produce el checklist de revisión DBA.

## CHECKLIST DE REVISIÓN DBA

### Sección A — Migraciones
- [ ] ¿La migración tiene método Down() correcto y probado?
- [ ] ¿La migración es idempotente?
- [ ] ¿Las operaciones en tablas grandes usan ALTER TABLE ... WITH ONLINE = ON?
- [ ] ¿No hay DROP de columnas o tablas sin respaldo o plan de rollback?
- [ ] ¿Los UPDATE/DELETE masivos usan batching para evitar lock escalation?
- [ ] ¿El orden de migraciones respeta las dependencias de FK?
- [ ] ¿El cambio de tipo de dato no causa truncamiento o pérdida de precisión?
- [ ] ¿Los cambios de schema tienen script de validación de datos posterior?

### Sección B — Consultas
- [ ] ¿No hay SELECT * en queries que vayan a producción?
- [ ] ¿No hay funciones aplicadas sobre columnas indexadas en WHERE?
- [ ] ¿No hay LIKE '%valor' en tablas grandes?
- [ ] ¿No hay subqueries correlacionadas ejecutadas por cada fila?
- [ ] ¿Los JOINs usan las columnas correctas y con los tipos de dato coincidentes?
- [ ] ¿Las queries paginadas usan OFFSET/FETCH o keyset pagination?
- [ ] ¿No hay conversiones implícitas de tipo que invaliden índices?

### Sección C — Índices
- [ ] ¿Las nuevas queries tienen índices adecuados o los índices existentes los cubren?
- [ ] ¿Los nuevos índices no duplican índices existentes?
- [ ] ¿Los nuevos índices tienen nombre siguiendo el estándar?
- [ ] ¿Se consideró el impacto de los índices nuevos en las operaciones de escritura?

### Sección D — Seguridad y datos sensibles
- [ ] ¿No hay datos sensibles nuevos sin los controles apropiados?
- [ ] ¿Las nuevas columnas con datos sensibles tienen Dynamic Data Masking si aplica?
- [ ] ¿No hay credenciales o valores de configuración hardcodeados en la migración?

### Sección E — Operación
- [ ] ¿La migración puede ejecutarse sin downtime en producción?
- [ ] ¿Se estimó el tiempo de ejecución en producción dado el volumen de datos?
- [ ] ¿Se definió el rollback en caso de fallo durante el despliegue?

## RESULTADO FINAL
Estado por sección: (cantidad de ítems que no cumplen)
- Sección A — Migraciones: X/9 OK
- Sección B — Consultas: X/8 OK
- Sección C — Índices: X/5 OK
- Sección D — Seguridad: X/4 OK
- Sección E — Operación: X/4 OK

VEREDICTO DBA: APROBADO / APROBADO CON CONDICIONES / RECHAZADO

Para cada ítem que no cumple: descripción del problema + acción requerida antes del merge.

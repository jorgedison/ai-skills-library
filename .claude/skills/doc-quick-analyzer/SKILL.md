---
name: doc-quick-analyzer
description: Resumen ejecutivo breve y conciso de cualquier documento .docx o .md
version: "1.0"
skill-type: analysis
argument-hint: "<ruta al archivo .docx o .md, o texto a analizar>"
allowed-tools: [Read, Glob]

input:
  accepts:
    - type: file
      formats: [.docx, .md, .txt]
      description: "Documento a analizar"
    - type: text
      description: "Texto o descripción del documento a analizar"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Sobre qué trata"
      required: true
      type: text
    - heading: "Puntos clave"
      required: true
      type: list
    - heading: "Actores / responsables"
      required: false
      type: text
    - heading: "Datos críticos"
      required: false
      type: text
    - heading: "Gaps o puntos ambiguos"
      required: false
      type: list

acceptance-criteria:
  - "Output máximo 300 palabras en total"
  - "Sección 'Sobre qué trata' es exactamente una oración"
  - "Sección 'Puntos clave' contiene entre 3 y 7 bullets sin redundancias"
  - "Secciones 'Actores / responsables', 'Datos críticos' y 'Gaps o puntos ambiguos' solo aparecen si aplican al documento"
  - "Sin texto introductorio ni cierre — respuesta directa"
---

Actúa como analista técnico-funcional senior. Lee el documento en $ARGUMENTS y genera un resumen ejecutivo breve.

## Sobre qué trata
Una sola oración que describe de qué trata el documento.

## Puntos clave
Lista de 3 a 7 bullets con los puntos más importantes del documento. Sin redundancias.

## Actores / responsables
Solo si aplica: quiénes aparecen como responsables o involucrados principales.

## Datos críticos
Solo si aplica: cifras, fechas, requisitos o condiciones que no deben perderse.

## Gaps o puntos ambiguos
Solo si aplica: información faltante o contradictoria detectada (máximo 3 items).

---
Sé directo. Sin introducciones ni cierres. Máximo 300 palabras en total.

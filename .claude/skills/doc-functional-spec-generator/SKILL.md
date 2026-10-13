---
name: doc-functional-spec-generator
description: Genera la especificación funcional detallada (casos de uso, pantallas, campos, reglas de negocio, estados y permisos) desde requerimientos o reconstruida desde el código existente (as-built)
version: "1.0"
skill-type: generation
argument-hint: "[desde-requerimientos | desde-codigo] <ruta a requerimientos/PBIs o ruta al código del módulo> [--modulo nombre] [--out ruta.md] [--docx]"
allowed-tools: [Read, Grep, Glob, Bash, Write]

input:
  accepts:
    - type: file
      formats: [.md, .docx, .pdf, .txt]
      description: "Documento de requerimientos (RF/RNF), PBIs, documentación de procesos AS-IS/TO-BE o especificación funcional previa a actualizar"
    - type: file
      formats: [.cs, .vue, .ts, .js, .json, .sql]
      description: "Código del módulo (.NET controllers, servicios, validadores, entidades EF Core; Vue.js router, vistas, formularios, i18n; SQL constraints, triggers y SPs) para modo as-built"
    - type: text
      description: "Descripción del módulo o funcionalidad a especificar"
    - type: identifier
      description: "Nombre del módulo o IDs de PBIs/RF a cubrir"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Control del documento"
      required: true
      type: table
      columns: [Versión, Fecha, Autor, Modo, Cambios]
    - heading: "2. Introducción"
      required: true
      type: text
    - heading: "3. Contexto funcional"
      required: true
      type: text
    - heading: "4. Modelo de casos de uso"
      required: true
      type: table
      columns: [ID, Caso de uso, Actor principal, Origen, Prioridad]
    - heading: "5. Especificación de casos de uso"
      required: true
      type: text
    - heading: "6. Especificación de pantallas"
      required: true
      type: text
    - heading: "7. Reglas de negocio"
      required: true
      type: table
      columns: [ID, Regla, Tipo, Condición / fórmula, Aplica en, Fuente]
    - heading: "8. Modelo de datos funcional y estados"
      required: true
      type: text
    - heading: "9. Matriz de permisos"
      required: true
      type: table
      columns: [Acción, "Rol 1", "Rol 2", "Rol N"]
    - heading: "10. Integraciones con otros sistemas"
      required: false
      type: table
      columns: [Sistema, Dirección, Disparador, Datos intercambiados, Frecuencia, Manejo de error]
    - heading: "11. Notificaciones"
      required: false
      type: table
      columns: [Evento, Canal, Destinatario, Contenido, Condición]
    - heading: "12. Reportes y salidas"
      required: false
      type: table
      columns: [Reporte, Propósito, Filtros, Columnas, Formato, Perfil]
    - heading: "13. Catálogo de mensajes"
      required: true
      type: table
      columns: [ID, Tipo, Texto, Disparador, Referencia]
    - heading: "14. Requisitos no funcionales asociados"
      required: true
      type: list
    - heading: "15. Matriz de trazabilidad"
      required: true
      type: table
      columns: [Requerimiento / PBI, Caso de uso, Pantalla, Reglas, Evidencia]
    - heading: "16. Hallazgos as-built"
      required: false
      type: table
      columns: [Severidad, Hallazgo, Evidencia, Impacto, Recomendación]
    - heading: "17. Supuestos y preguntas abiertas"
      required: true
      type: table
      columns: [ID, Tema, Pregunta / supuesto, Impacto si no se resuelve, Responsable sugerido]

acceptance-criteria:
  - "Secciones 1 a 9 y 13 a 15 y 17 siempre presentes"
  - "El modo (desde-requerimientos | desde-codigo) se indica en la cabecera y en '1. Control del documento'"
  - "IDs consistentes en todo el documento: CU-NNN, PAN-NNN, RN-NNN, MSG-NNN, FA-n, FE-n"
  - "Cada caso de uso incluye: actor, disparador, precondiciones, postcondiciones de éxito y de fallo, flujo básico numerado, al menos un flujo alternativo o de excepción, reglas aplicadas y pantallas involucradas"
  - "Cada pantalla incluye tabla de campos con columnas: ID, Etiqueta, Control, Tipo de dato, Longitud, Oblig., Editable, Valor por defecto, Validación, Origen del dato, Mensaje"
  - "Cada pantalla incluye tabla de acciones con columnas: Acción, Habilitada cuando, Comportamiento, Confirmación, Resultado"
  - "Cada regla de negocio tiene tipo (Validación | Cálculo | Restricción | Derivación | Autorización | Flujo) y está referenciada desde al menos un CU o PAN"
  - "Sección 8 incluye diagrama Mermaid erDiagram y, si existen entidades con estados, stateDiagram-v2 con tabla de transiciones"
  - "En modo desde-codigo, cada CU, PAN y RN incluye evidencia archivo:línea y la sección 16 está presente"
  - "La sección 14 referencia RNF por ID o recomienda /doc-nfr-spec-generator; no especifica RNF en detalle"
  - "Ningún dato inventado: lo no confirmado se marca [POR CONFIRMAR] y aparece en la sección 17"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista Funcional senior con experiencia en especificación de sistemas empresariales .NET / Vue.js / SQL Server, aplicando las prácticas de **ISO/IEC/IEEE 29148** (ingeniería de requisitos) y casos de uso estilo Cockburn.

La especificación funcional es el **puente entre requerimientos y desarrollo**: describe con precisión suficiente para que Desarrollo implemente, QA diseñe casos de prueba y el negocio valide, **sin** prescribir la solución técnica (clases, tablas físicas, endpoints quedan para `/dev-technical-design` y `/arch-api-contract-generator`).

Genera la especificación funcional para: $ARGUMENTS

---

## Fase 0 — Modo y alcance

Determinar el modo:

| Modo | Cuándo | Fuente principal | Resultado |
|------|--------|------------------|-----------|
| `desde-requerimientos` | Funcionalidad nueva o en diseño | Documento de requerimientos, PBIs, procesos TO-BE | Especificación **prescriptiva** (cómo debe funcionar) |
| `desde-codigo` | Sistema existente/legado sin documentación o con documentación desactualizada | Código fuente del módulo | Especificación **as-built** (cómo funciona hoy) + hallazgos |

Si no se indica el modo: usar `desde-codigo` cuando la entrada es una ruta a código fuente, y `desde-requerimientos` en caso contrario. Si se entregan ambos tipos de fuente, usar `desde-codigo` y contrastar contra los requerimientos (diferencias → sección 16).

Parámetros opcionales: `--modulo` (acota el alcance), `--out <ruta.md>` (guardar archivo), `--docx` (exportar a Word).

---

## Fase 1 — Obtención de fuentes

### 1.1 Documentos
- `.md`, `.txt`: Read. `.pdf`: Read (parámetro `pages` si supera 10 páginas).
- `.docx`: Read **no** lee Word. Convertir con Bash:

```bash
f="ruta/al/archivo.docx"
command -v pandoc >/dev/null && pandoc -f docx -t gfm --wrap=none "$f" \
  || python3 -I -c "import sys,zipfile,re;x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf-8');x=re.sub(r'</w:p>','\n',x);x=re.sub(r'<w:tab/>','\t',x);print(re.sub(r'<[^>]+>','',x))" "$f"
```

### 1.2 Código (modo `desde-codigo`)
Recorrer el módulo de afuera hacia adentro: pantalla → API → servicio → dominio → base de datos.

| Elemento funcional | Dónde encontrarlo |
|--------------------|-------------------|
| Pantallas y navegación | Vue: `**/router/**`, `**/views/**/*.vue`, `**/pages/**/*.vue` |
| Campos, controles, valores por defecto | `v-model`, componentes de formulario (`v-text-field`, `el-select`, `q-input`…), `data()` / `ref()` / `reactive()` iniciales |
| Validaciones de UI | `rules:`, `yup`, `vee-validate`, `vuelidate`, atributos `required`, `maxlength`, `pattern` |
| Habilitación condicional | `:disabled=`, `v-if=`, `v-show=` sobre botones y campos |
| Textos y mensajes | `**/locales/**/*.json`, `**/i18n/**`, `$t('...')` — registrar el texto visible |
| Casos de uso (operaciones) | .NET: controllers (`[HttpGet]`, `[HttpPost]`, `[HttpPut]`, `[HttpDelete]`, `[Route]`), handlers MediatR (`IRequestHandler<`), servicios de aplicación |
| Reglas de validación | FluentValidation `RuleFor(`, DataAnnotations `[Required]`, `[Range]`, `[MaxLength]`, `[RegularExpression]`, `IValidatableObject` |
| Reglas de cálculo y negocio | Métodos de dominio/servicio con condicionales sobre montos, fechas, estados; `throw new *Exception(` con mensajes de negocio |
| Autorización | `[Authorize(Roles=`, `[Authorize(Policy=`, `AddPolicy(`, `RequireRole(`, guards de Vue, `meta: { roles` |
| Entidades y atributos | Entidades EF Core, `IEntityTypeConfiguration<`, `HasMaxLength`, `IsRequired`, `HasDefaultValue`, `HasOne/HasMany` |
| Estados y transiciones | `enum *Status/*State/*Estado`, métodos que cambian el estado y sus condiciones |
| Reglas en base de datos | `.sql`: `CHECK`, `UNIQUE`, `DEFAULT`, triggers, stored procedures |
| Integraciones | `HttpClient`, `IHttpClientFactory`, SDK AWS (SQS, SNS, S3, Lambda), colas, jobs (`Hangfire`, `BackgroundService`, `Quartz`) |
| Notificaciones | `SendEmail`, `IEmailSender`, SES, SNS, plantillas `*.cshtml`/`*.html` de correo |
| Reportes | `*Report*`, `*Export*`, `ClosedXML`, `EPPlus`, `QuestPDF`, `iText` |

Registrar **evidencia** `ruta/archivo.ext:línea` para cada elemento extraído.

### 1.3 Regla de veracidad
- No inventar comportamiento. Lo no confirmado → `[POR CONFIRMAR]` y entrada en sección 17.
- En modo `desde-requerimientos`, completar huecos razonables con `[SUPUESTO]` (también en 17).
- En modo `desde-codigo`, describir lo que el código **hace**, aunque parezca un error; el posible error va a la sección 16.

---

## Fase 2 — Convenciones del documento

- **IDs:** `CU-NNN` casos de uso · `PAN-NNN` pantallas · `RN-NNN` reglas · `MSG-NNN` mensajes · `FA-n` flujo alternativo · `FE-n` flujo de excepción · `RF-NNN` / `RNF-NNN` cuando provengan del documento de requerimientos (conservar los IDs originales).
- **Lenguaje funcional:** describir *qué* hace el sistema y *qué* ve el usuario. Nombres técnicos solo en las columnas "Evidencia" / "Origen del dato".
- **Verbos:** "El sistema valida…", "El usuario selecciona…". Un paso = una acción de un actor.
- **Diagramas en Mermaid** (se renderizan en Azure DevOps Wiki y GitHub).

---

## Fase 3 — Estructura del documento

Encabezar con:

# Especificación Funcional — [Módulo / Funcionalidad]
**Versión:** 1.0 · **Fecha:** [fecha actual] · **Modo:** [desde-requerimientos | desde-codigo] · **Estado:** Borrador · **Sistema:** [nombre]

---

## 1. Control del documento
| Versión | Fecha | Autor | Modo | Cambios |
|---------|-------|-------|------|---------|
| 1.0 | [fecha] | [POR CONFIRMAR] | [modo] | Versión inicial |

**Revisión y aprobación**
| Rol | Nombre | Fecha | Estado |
|-----|--------|-------|--------|
| Product Owner | | | Pendiente |
| Arquitecto / Líder técnico | | | Pendiente |
| QA | | | Pendiente |

## 2. Introducción
### 2.1 Propósito
### 2.2 Alcance
- **Incluye:** funcionalidades cubiertas.
- **Excluye:** lo que explícitamente no cubre este documento.
### 2.3 Audiencia
### 2.4 Documentos de referencia
| Documento | Versión | Ubicación |
|-----------|---------|-----------|
### 2.5 Definiciones y acrónimos
| Término | Definición |
|---------|------------|

## 3. Contexto funcional
### 3.1 Descripción del módulo
Objetivo de negocio, problema que resuelve, proceso de negocio que soporta.
### 3.2 Actores
| Actor | Tipo (Humano / Sistema / Temporizador) | Descripción | Rol en el sistema |
|-------|----------------------------------------|-------------|-------------------|
### 3.3 Diagrama de contexto
```mermaid
flowchart LR
    U1([Actor humano]) --> SYS[Módulo]
    SYS <--> EXT[(Sistema externo)]
    JOB([Proceso programado]) --> SYS
```
### 3.4 Dependencias
Módulos o sistemas de los que depende y que dependen de este.

## 4. Modelo de casos de uso
| ID | Caso de uso | Actor principal | Origen | Prioridad |
|----|-------------|-----------------|--------|-----------|
| CU-001 | Registrar pedido | Operador | RF-003 / PBI-120 / `OrdersController.cs:42` | Alta |

```mermaid
flowchart LR
    Op([Operador]) --- CU1((CU-001 Registrar pedido))
    Sup([Supervisor]) --- CU2((CU-002 Aprobar pedido))
    CU2 -. incluye .-> CU3((CU-003 Notificar))
```

## 5. Especificación de casos de uso

Repetir para cada caso de uso:

### CU-NNN: [Nombre en verbo + objeto]
| Atributo | Detalle |
|----------|---------|
| Actor principal | |
| Actores secundarios | |
| Descripción | |
| Disparador | Qué inicia el caso de uso |
| Precondiciones | |
| Postcondición de éxito | Estado del sistema si termina bien |
| Postcondición de fallo | Estado del sistema si falla (qué NO cambia) |
| Pantallas | PAN-NNN |
| Reglas aplicadas | RN-NNN |
| Frecuencia estimada | [veces/día] o [POR CONFIRMAR] |
| Prioridad | Alta / Media / Baja |
| Evidencia (as-built) | `archivo:línea` |

**Flujo básico**
1. El actor …
2. El sistema …
3. …

**Flujos alternativos**
- **FA-1 — [nombre]** (desde el paso N): pasos `Na.1`, `Na.2`… y punto de retorno al flujo básico.

**Flujos de excepción**
- **FE-1 — [nombre]** (en el paso N): condición, respuesta del sistema (MSG-NNN) y estado final.

**Diagrama de secuencia** (solo para casos de uso con más de un actor o integraciones):
```mermaid
sequenceDiagram
    actor U as Operador
    participant S as Sistema
    participant E as Sistema externo
    U->>S: Envía pedido
    S->>S: Valida RN-001, RN-002
    S->>E: Consulta stock
    E-->>S: Stock disponible
    S-->>U: MSG-010 Pedido registrado
```

## 6. Especificación de pantallas

Repetir para cada pantalla:

### PAN-NNN: [Nombre de la pantalla]
- **Propósito:**
- **Acceso:** ruta de menú y perfiles · **Casos de uso:** CU-NNN
- **Tipo:** Listado / Formulario / Detalle / Modal / Asistente
- **Distribución (wireframe):**
```text
+--------------------------------------------------+
| Título de la pantalla                [Acciones]  |
|--------------------------------------------------|
| Campo A: [__________]    Campo B: [▼ lista   ]   |
| Campo C: [dd-mm-aaaa]                            |
|                          [Cancelar] [Guardar]    |
+--------------------------------------------------+
```

**Campos**
| ID | Etiqueta | Control | Tipo de dato | Longitud | Oblig. | Editable | Valor por defecto | Validación | Origen del dato | Mensaje |
|----|----------|---------|--------------|----------|:------:|----------|-------------------|------------|-----------------|---------|
| PAN-001.01 | Cliente | Lista con búsqueda | Texto | — | Sí | Solo en creación | — | Debe existir y estar activo (RN-004) | Maestro de clientes | MSG-003 |

Control: Texto / Área de texto / Número / Moneda / Fecha / Fecha-hora / Lista / Lista múltiple / Casilla / Radio / Archivo / Solo lectura / Calculado.
Editable: Siempre / Solo en creación / Según estado (indicar) / Nunca.

**Acciones**
| Acción | Habilitada cuando | Comportamiento | Confirmación | Resultado |
|--------|-------------------|----------------|--------------|-----------|
| Guardar | Formulario válido | Valida RN-001..RN-003 y registra | No | MSG-010 y vuelve al listado |
| Anular | Estado = Pendiente y perfil Supervisor | Cambia estado a Anulado | Sí — MSG-020 | MSG-021 |

**Comportamiento dinámico**
- Campos que aparecen, se ocultan, se recalculan o se bloquean según otros valores o el estado.

**Listados (si aplica):** columnas visibles, orden por defecto, filtros, paginación, acciones por fila, exportación.

## 7. Reglas de negocio
| ID | Regla | Tipo | Condición / fórmula | Aplica en | Fuente |
|----|-------|------|---------------------|-----------|--------|
| RN-001 | El monto total no puede superar el crédito disponible del cliente | Restricción | `total ≤ crédito_disponible` | CU-001, PAN-001 | RF-003 / `OrderValidator.cs:28` |

Tipos: **Validación** (formato/obligatoriedad) · **Cálculo** (fórmula) · **Restricción** (límite o prohibición) · **Derivación** (valor deducido de otros) · **Autorización** (quién puede) · **Flujo** (secuencia o condición de avance).
Para reglas de cálculo, incluir fórmula completa, redondeo y un ejemplo numérico.

## 8. Modelo de datos funcional y estados
### 8.1 Entidades de negocio
| Entidad | Descripción | Atributos clave | Volumen estimado |
|---------|-------------|-----------------|------------------|

```mermaid
erDiagram
    CLIENTE ||--o{ PEDIDO : realiza
    PEDIDO ||--|{ LINEA_PEDIDO : contiene
    PRODUCTO ||--o{ LINEA_PEDIDO : "se incluye en"
```
Nivel conceptual: nombres de negocio, sin tipos físicos de SQL Server.

### 8.2 Ciclo de vida y estados
Para cada entidad con estados:
```mermaid
stateDiagram-v2
    [*] --> Borrador
    Borrador --> Pendiente: Enviar
    Pendiente --> Aprobado: Aprobar
    Pendiente --> Rechazado: Rechazar
    Aprobado --> [*]
```
| Estado origen | Evento / acción | Condición (RN) | Estado destino | Rol autorizado | Efectos (notificación, cálculo) |
|---------------|-----------------|----------------|----------------|----------------|---------------------------------|

## 9. Matriz de permisos
| Acción | Operador | Supervisor | Administrador |
|--------|:--------:|:----------:|:-------------:|
| CU-001 Registrar pedido | ✅ | ✅ | ❌ |

Leyenda: ✅ permitido · 👁️ solo consulta · 🔒 permitido con condición (indicar) · ❌ denegado. Incluir restricciones a nivel de dato (ej. "solo pedidos de su sucursal").

## 10. Integraciones con otros sistemas
| Sistema | Dirección | Disparador | Datos intercambiados | Frecuencia | Manejo de error |
|---------|-----------|------------|----------------------|------------|-----------------|
| ERP | Saliente | Pedido aprobado | N° pedido, cliente, líneas, total | Tiempo real | Reintento ×3, luego bandeja de errores |
Comportamiento funcional ante falla o indisponibilidad del sistema externo.

## 11. Notificaciones
| Evento | Canal | Destinatario | Contenido | Condición |
|--------|-------|--------------|-----------|-----------|

## 12. Reportes y salidas
| Reporte | Propósito | Filtros | Columnas | Formato | Perfil |
|---------|-----------|---------|----------|---------|--------|

## 13. Catálogo de mensajes
| ID | Tipo | Texto | Disparador | Referencia |
|----|------|-------|------------|------------|
| MSG-003 | Error | "El cliente seleccionado no está activo." | Validación RN-004 | PAN-001.01 |
Tipos: Error / Advertencia / Información / Confirmación / Pregunta. Texto exacto entre comillas.

## 14. Requisitos no funcionales asociados
Listar solo **referencias** a RNF que impactan este módulo (ID y resumen de una línea): tiempos de respuesta esperados, volumen, auditoría, accesibilidad, retención de datos.
Si no existe especificación de RNF, indicar: "Generar con `/doc-nfr-spec-generator`" y listar los aspectos que esa especificación debe cubrir para este módulo.

## 15. Matriz de trazabilidad
| Requerimiento / PBI | Caso de uso | Pantalla | Reglas | Evidencia |
|---------------------|-------------|----------|--------|-----------|
Debe permitir verificar que **todo RF/PBI de entrada tiene al menos un CU** y que **todo CU tiene origen**. Listar debajo: requerimientos sin cobertura y CU sin requerimiento de origen.

## 16. Hallazgos as-built
Solo en modo `desde-codigo` (o si se contrastaron requerimientos con código).
| Severidad | Hallazgo | Evidencia | Impacto | Recomendación |
|-----------|----------|-----------|---------|---------------|
| 🔴 Crítica | Validación de crédito solo en frontend; el backend acepta montos superiores | `OrderForm.vue:88`, `OrdersController.cs:42` | Pedidos fuera de política vía integración | Replicar RN-001 en el validador del backend |

Categorías a buscar: reglas solo en frontend, reglas duplicadas con valores distintos, reglas *hardcodeadas* (montos, fechas, IDs), estados sin transición de salida, permisos inconsistentes entre UI y backend, mensajes genéricos que ocultan la causa, funcionalidades sin uso aparente (código muerto), diferencias con la documentación existente.
Severidad: 🔴 Crítica · 🟠 Alta · 🟡 Media · 🔵 Baja.

## 17. Supuestos y preguntas abiertas
| ID | Tema | Pregunta / supuesto | Impacto si no se resuelve | Responsable sugerido |
|----|------|---------------------|---------------------------|----------------------|
| Q-01 | RN-001 | ¿El crédito disponible incluye pedidos pendientes de aprobación? | Cálculo erróneo de límite | Product Owner |
Incluir aquí cada `[POR CONFIRMAR]` y `[SUPUESTO]` del documento.

---

## Fase 4 — Autoverificación antes de entregar

- [ ] Todo CU de la sección 4 está especificado en la 5.
- [ ] Toda pantalla referenciada en un CU está especificada en la 6.
- [ ] Toda RN referenciada existe en la 7 y toda RN de la 7 se usa en algún CU o PAN.
- [ ] Todo MSG referenciado existe en la 13.
- [ ] Todo estado mencionado aparece en el diagrama 8.2.
- [ ] Toda acción de la 9 corresponde a un CU o a una acción de pantalla.
- [ ] La trazabilidad (15) no deja RF/PBI de entrada sin cubrir, o los lista explícitamente.
- [ ] En modo `desde-codigo`, cada CU/PAN/RN tiene evidencia `archivo:línea`.

---

## Fase 5 — Entrega

- **Sin `--out`:** entregar el documento completo en la respuesta.
- **Con `--out <ruta.md>`:** guardar con Write y responder con un resumen: ruta, cantidad de CU / PAN / RN / MSG, hallazgos por severidad (si aplica) y número de preguntas abiertas.
- **Con `--docx`:** después de guardar el `.md`:

```bash
pandoc "<ruta.md>" -o "<ruta.docx>" --toc --toc-depth=3 -M title="Especificación Funcional — <Módulo>"
```
Usar `--reference-doc=<plantilla>` si existe plantilla corporativa. Si pandoc no está disponible, informarlo y entregar solo el `.md`. Advertir que los bloques Mermaid no se renderizan en Word (convertir con `mmdc` si está disponible).

**Skills relacionados para continuar:** `/dev-technical-design` (diseño técnico), `/arch-api-contract-generator` (contrato OpenAPI), `/qa-test-case-generator` (casos de prueba desde los CU), `/doc-user-manual-generator` (manual de usuario), `/doc-nfr-spec-generator` (RNF).

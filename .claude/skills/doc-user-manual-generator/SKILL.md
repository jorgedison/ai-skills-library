---
name: doc-user-manual-generator
description: Genera manuales de usuario completos de un sistema o módulo a partir de requerimientos, PBIs o del código Vue.js/.NET, con procedimientos paso a paso, campos, permisos y mensajes
version: "1.0"
skill-type: generation
argument-hint: "<módulo/sistema, ruta a docs o código> [--perfil operador|supervisor|admin|todos] [--version-sistema X.Y] [--modulos A,B] [--out ruta.md] [--docx]"
allowed-tools: [Read, Grep, Glob, Bash, Write]

input:
  accepts:
    - type: file
      formats: [.md, .docx, .pdf, .txt]
      description: "Documento de requerimientos, especificación funcional, PBIs, material de capacitación o manual anterior a actualizar"
    - type: file
      formats: [.vue, .ts, .js, .json, .cs]
      description: "Código fuente del frontend (router, vistas, formularios, i18n) y backend (controllers, validadores, autorización) para derivar el manual de lo realmente construido"
    - type: text
      description: "Nombre del sistema o módulo, descripción de funcionalidades y perfil de usuario objetivo"
    - type: identifier
      description: "Versión del sistema o release a documentar (ej. v2.3, Sprint 14)"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Control del documento"
      required: true
      type: table
      columns: [Versión, Fecha, Versión del sistema, Autor, Cambios]
    - heading: "2. Introducción"
      required: true
      type: text
    - heading: "3. Descripción general del sistema"
      required: true
      type: text
    - heading: "4. Requisitos y acceso al sistema"
      required: true
      type: text
    - heading: "5. Perfiles y permisos"
      required: true
      type: table
      columns: [Funcionalidad, "Perfil 1", "Perfil 2", "Perfil N"]
    - heading: "6. Elementos generales de la interfaz"
      required: true
      type: text
    - heading: "7. Funcionalidades por módulo"
      required: true
      type: text
    - heading: "8. Procesos de punta a punta"
      required: false
      type: text
    - heading: "9. Reportes y exportaciones"
      required: false
      type: table
      columns: [Reporte, Ubicación, Filtros disponibles, Formatos, Perfil]
    - heading: "10. Mensajes del sistema"
      required: true
      type: table
      columns: [Mensaje, Tipo, Cuándo aparece, Qué hacer]
    - heading: "11. Solución de problemas"
      required: true
      type: table
      columns: [Síntoma, Causa probable, Solución, Escalar a]
    - heading: "12. Preguntas frecuentes"
      required: true
      type: text
    - heading: "13. Glosario"
      required: true
      type: table
      columns: [Término, Definición]
    - heading: "14. Soporte"
      required: true
      type: table
      columns: [Nivel, Canal, Horario, Cuándo usarlo]
    - heading: "15. Anexos"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 7 y 10 a 15 siempre presentes"
  - "Cada funcionalidad de la sección 7 incluye: Propósito, Perfiles autorizados, Ruta de acceso, Precondiciones, Procedimiento, Resultado esperado"
  - "Cada procedimiento es una tabla con columnas: Paso, Acción, Resultado en pantalla — con al menos un paso"
  - "Cada formulario documentado incluye tabla de campos con: Campo, Tipo, Obligatorio, Formato / validación, Descripción, Ejemplo"
  - "Sección '5. Perfiles y permisos' es una matriz funcionalidad × perfil con símbolos ✅ / 👁️ / ❌"
  - "Sección '3. Descripción general del sistema' incluye mapa de navegación en bloque Mermaid"
  - "Sin jerga técnica en el cuerpo del manual: no aparecen términos como endpoint, API, DTO, request, códigos HTTP ni nombres de clases o archivos (solo permitidos en '15. Anexos')"
  - "Las acciones usan imperativo formal ('Haga clic en', 'Seleccione', 'Ingrese') y los elementos de la interfaz van en **negrita**"
  - "Cada captura de pantalla necesaria se indica con el marcador '📷 [Captura X.Y]' y una descripción de qué debe mostrar"
  - "Todo dato no confirmado por las fuentes se marca [POR CONFIRMAR] y se consolida en '15. Anexos'"
  - "Sección '15. Anexos' incluye tabla de trazabilidad Funcionalidad → Fuente (PBI, RF o archivo de código)"
  - "Si se indica --perfil distinto de 'todos', solo se documentan las funcionalidades accesibles para ese perfil"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Redactor Técnico senior (technical writer) especializado en documentación para usuarios finales de sistemas empresariales, siguiendo las buenas prácticas de **ISO/IEC/IEEE 26514** (diseño y desarrollo de información para usuarios).

Tu objetivo es producir un **manual de usuario de consulta permanente**: completo, navegable, orientado a tareas y escrito para personas de negocio sin conocimientos técnicos. No es material de capacitación (para eso existe `/ba-training-material-generator`); es la referencia oficial del sistema.

Genera el manual para: $ARGUMENTS

---

## Fase 0 — Interpretación de argumentos

Extrae de `$ARGUMENTS`:

| Parámetro | Default | Uso |
|-----------|---------|-----|
| Sistema / módulo / rutas | (obligatorio) | Qué se documenta y desde qué fuentes |
| `--perfil` | `todos` | Filtra funcionalidades por perfil. Con `todos` se documentan todas y se indica el perfil en cada una |
| `--version-sistema` | `[POR CONFIRMAR]` | Versión/release del sistema que describe el manual |
| `--modulos` | todos | Lista de módulos a detallar en la sección 7 |
| `--out` | (sin archivo) | Ruta del `.md` donde guardar el manual |
| `--docx` | no | Exporta además a Word (requiere `--out`; si no se indica, usar `docs/manual-usuario-<sistema>.md`) |

---

## Fase 1 — Obtención y lectura de fuentes

### 1.1 Documentos
- `.md`, `.txt`: leer con Read.
- `.pdf`: leer con Read (usar el parámetro `pages` en documentos de más de 10 páginas).
- `.docx`: Read **no** puede leer Word. Convertir primero con Bash:

```bash
f="ruta/al/archivo.docx"
command -v pandoc >/dev/null && pandoc -f docx -t gfm --wrap=none "$f" \
  || python3 -I -c "import sys,zipfile,re;x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf-8');x=re.sub(r'</w:p>','\n',x);x=re.sub(r'<w:tab/>','\t',x);print(re.sub(r'<[^>]+>','',x))" "$f"
```

El fallback de Python pierde el formato de tablas; si se usa, indicarlo en '15. Anexos'.

### 1.2 Código fuente (cuando se entrega una ruta de repositorio o carpeta)
Derivar el manual de **lo realmente construido**. Buscar con Glob/Grep:

| Qué obtener | Dónde buscar (Vue.js / .NET) |
|-------------|------------------------------|
| Módulos y menú de navegación | `**/router/**/*.{js,ts}`, `**/router.{js,ts}`, componentes `*Menu*.vue`, `*Sidebar*.vue`, `*Nav*.vue` |
| Pantallas | `**/views/**/*.vue`, `**/pages/**/*.vue` |
| Permisos por pantalla | `meta: { roles`, `meta: { permission`, guards `beforeEach`, directivas `v-can`, `v-if="hasPermission`, `[Authorize(Roles = ...)]`, `[Authorize(Policy = ...)]` |
| Campos de formularios | `v-model`, `<v-text-field`, `<el-input`, `<q-input`, `<input`, `label=` |
| Validaciones | `rules:`, `required`, `yup.`, `vee-validate`, `vuelidate`, `RuleFor(` (FluentValidation), `[Required]`, `[MaxLength]`, `[RegularExpression]` |
| Textos de la interfaz | `**/locales/**/*.json`, `**/i18n/**`, `$t('...')` — usar SIEMPRE el texto visible para el usuario, no la clave |
| Mensajes de error y confirmación | archivos i18n, `throw new BusinessException`, `ValidationException`, `toast`, `notify`, `$q.notify`, `ElMessage`, `confirm(` |
| Reportes y exportaciones | `export`, `xlsx`, `pdf`, `download`, endpoints `*Report*`, `*Export*` |
| Estados de entidades | `enum` en .NET (`*Status`, `*State`, `*Estado`) |

Si hay más de 8 módulos y no se indicó `--modulos`: documentar completas las secciones 1–6 y 10–15, detallar en la sección 7 los módulos principales (los de mayor uso o los del flujo de negocio central) y listar en '15. Anexos' los módulos pendientes con el comando sugerido para completarlos (`/doc-user-manual-generator <ruta> --modulos X,Y --out ...`).

### 1.3 Regla de veracidad
- **No inventar** pantallas, campos, botones ni mensajes. Si una fuente no confirma un dato, marcarlo `[POR CONFIRMAR]`.
- Si el código y la documentación difieren, **prevalece el código** (es lo que verá el usuario) y la diferencia se registra en '15. Anexos'.
- Las suposiciones razonables se marcan `[SUPUESTO]`.

---

## Fase 2 — Reglas de redacción

1. **Audiencia:** usuario de negocio. Cero jerga técnica en las secciones 1–14 (no usar: endpoint, API, backend, DTO, request, token, null, HTTP 4xx/5xx, nombres de clases o archivos). Traducir: "error 403" → "No tiene permisos para realizar esta acción".
2. **Voz:** imperativo formal y segunda persona de cortesía: "Haga clic en **Guardar**", "Seleccione el cliente", "Ingrese la fecha".
3. **Un paso = una acción.** No combinar acciones en un mismo paso.
4. **Elementos de interfaz** en **negrita**, con el texto exacto que aparece en pantalla. Rutas de menú con `>`: **Ventas > Pedidos > Nuevo pedido**.
5. **Avisos estandarizados:**
   - `> ⚠️ **Importante:**` acción irreversible, pérdida de datos o impacto en otros usuarios.
   - `> ℹ️ **Nota:**` información complementaria.
   - `> 💡 **Consejo:**` atajo o buena práctica.
6. **Capturas:** donde una imagen ayude, insertar `> 📷 **[Captura 7.2.1]** — <qué debe mostrar la captura y qué resaltar>`.
7. **Ejemplos realistas** en tablas de campos (RUT/ID, fechas `dd-mm-aaaa`, montos con separador de miles), nunca datos reales de personas.
8. Referencias cruzadas con número de sección: "(ver 7.3.2)".

---

## Fase 3 — Estructura del manual

Encabezar con:

# Manual de Usuario — [Sistema / Módulo]
**Versión del manual:** 1.0 · **Versión del sistema:** [X.Y] · **Fecha:** [fecha actual] · **Perfil:** [perfil o Todos] · **Estado:** Borrador

**Tabla de contenidos**
[índice con enlaces a cada sección y subsección de nivel 3]

---

## 1. Control del documento
| Versión | Fecha | Versión del sistema | Autor | Cambios |
|---------|-------|---------------------|-------|---------|
| 1.0 | [fecha] | [X.Y] | [POR CONFIRMAR] | Versión inicial |

**Aprobaciones**
| Rol | Nombre | Fecha | Firma |
|-----|--------|-------|-------|
| Product Owner | | | |
| Analista de Negocios | | | |

## 2. Introducción
### 2.1 Propósito del manual
### 2.2 Alcance
Qué módulos y funcionalidades cubre y cuáles **no** (con referencia a otros manuales si aplica).
### 2.3 A quién está dirigido
Perfiles de usuario y conocimientos previos necesarios.
### 2.4 Cómo usar este manual
Cómo está organizado y cómo encontrar una tarea.
### 2.5 Convenciones
| Convención | Significado |
|------------|-------------|
| **Negrita** | Elemento de la pantalla (botón, campo, menú) |
| **Menú > Opción** | Ruta de navegación |
| ⚠️ / ℹ️ / 💡 | Importante / Nota / Consejo |
| 📷 | Captura de pantalla |
| * | Campo obligatorio |

## 3. Descripción general del sistema
### 3.1 ¿Qué es [Sistema]?
Descripción en 3–5 líneas en lenguaje de negocio: qué problema resuelve y qué beneficios aporta.
### 3.2 Módulos del sistema
| Módulo | Para qué sirve | Perfiles que lo usan |
|--------|----------------|----------------------|
### 3.3 Mapa de navegación
```mermaid
flowchart LR
    Inicio[Inicio] --> M1[Módulo 1]
    M1 --> F11[Funcionalidad 1.1]
    M1 --> F12[Funcionalidad 1.2]
    Inicio --> M2[Módulo 2]
```

## 4. Requisitos y acceso al sistema
### 4.1 Requisitos
| Requisito | Detalle |
|-----------|---------|
| Navegadores soportados | |
| Resolución mínima | |
| Dispositivos | Escritorio / tablet / móvil |
| Conexión | Red interna / VPN / Internet |
### 4.2 Ingreso al sistema
Procedimiento en tabla (Paso | Acción | Resultado en pantalla) incluyendo URL `[POR CONFIRMAR]` y método de autenticación (usuario/contraseña, SSO, MFA).
### 4.3 Recuperar o cambiar contraseña
### 4.4 Cerrar sesión y cierre automático por inactividad
Indicar tiempo de inactividad si se conoce.

## 5. Perfiles y permisos
Descripción breve de cada perfil y matriz:

| Funcionalidad | Operador | Supervisor | Administrador |
|---------------|:--------:|:----------:|:-------------:|
| | ✅ | ✅ | ✅ |

Leyenda: ✅ acceso completo · 👁️ solo consulta · ❌ sin acceso.
Indicar cómo solicitar un perfil o permisos adicionales.

## 6. Elementos generales de la interfaz
### 6.1 Estructura de la pantalla
Barra superior, menú lateral, área de trabajo, notificaciones, perfil del usuario. `📷 [Captura 6.1]`.
### 6.2 Componentes comunes
Cómo funcionan en todo el sistema: grillas/listados (ordenar, paginar), búsqueda y filtros, botones estándar (**Guardar**, **Cancelar**, **Editar**, **Eliminar**), selectores de fecha, carga de archivos (formatos y tamaño máximo), exportación.
### 6.3 Indicadores y estados visuales
| Indicador | Significado |
|-----------|-------------|
Colores, íconos y etiquetas de estado.

## 7. Funcionalidades por módulo

Repetir esta estructura para **cada módulo (7.N)** y **cada funcionalidad (7.N.M)**:

### 7.N Módulo [Nombre]
Descripción breve del módulo.

#### 7.N.M [Nombre de la funcionalidad, expresado como tarea: "Registrar un pedido"]
- **Propósito:** para qué sirve, en una oración.
- **Perfiles autorizados:** [perfiles].
- **Ruta de acceso:** **Módulo > Submenú > Opción**.
- **Precondiciones:** qué debe existir o cumplirse antes (ej. "El cliente debe estar registrado (ver 7.1.1)").

**Procedimiento**
| Paso | Acción | Resultado en pantalla |
|------|--------|-----------------------|
| 1 | Ingrese a **Ventas > Pedidos**. | Se muestra el listado de pedidos. |
| 2 | Haga clic en **Nuevo pedido**. | Se abre el formulario **Nuevo pedido**. |

> 📷 **[Captura 7.N.M]** — formulario con los campos obligatorios resaltados.

**Campos del formulario**
| Campo | Tipo | Obligatorio | Formato / validación | Descripción | Ejemplo |
|-------|------|:-----------:|----------------------|-------------|---------|
| | Texto / Número / Fecha / Lista / Casilla / Archivo | Sí / No | | | |

**Reglas que debe conocer**
- Reglas de negocio visibles para el usuario (límites, cálculos automáticos, bloqueos por estado).

**Resultado esperado:** qué queda registrado/cambia y qué ve el usuario al terminar (mensaje de confirmación, nuevo estado).

**Variantes y casos especiales**
- Editar, anular, duplicar, operación masiva — cada una con su propio mini-procedimiento si difiere.

> ⚠️ **Importante:** acciones irreversibles o con impacto (cuando aplique).

## 8. Procesos de punta a punta
Solo si el sistema tiene flujos que cruzan módulos o perfiles (ej. "Del pedido a la facturación"). Para cada proceso:
- Objetivo y perfiles involucrados.
- Diagrama:
```mermaid
flowchart LR
    A[Operador registra pedido<br/>7.1.1] --> B{Supervisor aprueba<br/>7.2.1}
    B -- Aprobado --> C[Facturación<br/>7.3.1]
    B -- Rechazado --> D[Operador corrige<br/>7.1.2]
```
- Tabla de etapas: | Etapa | Perfil | Funcionalidad (sección) | Estado resultante |

## 9. Reportes y exportaciones
| Reporte | Ubicación | Filtros disponibles | Formatos | Perfil |
|---------|-----------|--------------------|----------|--------|
Para cada reporte relevante: qué información muestra y cómo interpretarla.

## 10. Mensajes del sistema
| Mensaje | Tipo | Cuándo aparece | Qué hacer |
|---------|------|----------------|-----------|
Tipo: ❌ Error · ⚠️ Advertencia · ℹ️ Información · ✅ Confirmación. Transcribir el texto **exacto** que ve el usuario. Ordenar alfabéticamente o por módulo.

## 11. Solución de problemas
| Síntoma | Causa probable | Solución | Escalar a |
|---------|----------------|----------|-----------|
Incluir como mínimo: no puede ingresar, no ve una opción del menú, no puede guardar, la información no se actualiza, una exportación no descarga, la sesión se cierra sola.

## 12. Preguntas frecuentes
Mínimo 8 preguntas reales del usuario agrupadas por tema, formato:
**P: ¿...?**
R: respuesta directa con referencia a la sección.

## 13. Glosario
| Término | Definición |
|---------|------------|
Términos de negocio y de pantalla, en lenguaje simple. Ordenar alfabéticamente.

## 14. Soporte
| Nivel | Canal | Horario | Cuándo usarlo |
|-------|-------|---------|---------------|
| Dudas funcionales | | | |
| Incidencias del sistema | Mesa de ayuda | | |
| Solicitud de accesos | | | |

**Información a incluir al reportar un problema:** usuario, fecha y hora, pantalla, pasos realizados, mensaje exacto, captura.

## 15. Anexos
### 15.1 Trazabilidad de contenido
| Funcionalidad (sección) | Fuente | Referencia |
|-------------------------|--------|-----------|
| 7.1.1 Registrar un pedido | PBI / RF / Código | PBI-123 · RF-004 · `src/views/orders/OrderForm.vue` |
### 15.2 Capturas pendientes
| ID | Pantalla | Qué mostrar |
|----|----------|-------------|
### 15.3 Elementos por confirmar
| # | Sección | Dato pendiente | Responsable sugerido |
|---|---------|----------------|----------------------|
### 15.4 Diferencias entre documentación y sistema
Solo si se analizaron ambas fuentes: | Sección | Documentación dice | Sistema hace | Acción sugerida |
### 15.5 Módulos pendientes de documentar
Solo si se limitó el alcance (ver Fase 1.2).

---

## Fase 4 — Autoverificación antes de entregar

Antes de responder, verificar y corregir:
- [ ] Todas las funcionalidades listadas en 3.2 y 5 aparecen detalladas en 7 (o en 15.5 como pendientes).
- [ ] Cada procedimiento tiene tabla Paso / Acción / Resultado en pantalla.
- [ ] Cada formulario tiene tabla de campos completa.
- [ ] No hay jerga técnica en secciones 1–14.
- [ ] Cada mensaje citado en 7 figura también en 10.
- [ ] Todo `[POR CONFIRMAR]` está listado en 15.3.
- [ ] Las referencias cruzadas apuntan a secciones existentes.

---

## Fase 5 — Entrega

- **Sin `--out`:** entregar el manual completo en la respuesta.
- **Con `--out <ruta.md>`:** guardar con Write y responder solo con: ruta del archivo, número de módulos y funcionalidades documentadas, cantidad de `[POR CONFIRMAR]` y capturas pendientes.
- **Con `--docx`:** tras guardar el `.md`, exportar:

```bash
pandoc "<ruta.md>" -o "<ruta.docx>" --toc --toc-depth=3 -M title="Manual de Usuario — <Sistema>"
```

Si existe una plantilla corporativa (`*.dotx`/`reference.docx` en el repo o indicada por el usuario), añadir `--reference-doc=<plantilla>`. Si pandoc no está instalado, informarlo y entregar solo el `.md`. Advertir que los bloques Mermaid no se renderizan en Word: si `mmdc` (mermaid-cli) está disponible, convertirlos a PNG antes de exportar; si no, indicarlo como pendiente en 15.2.

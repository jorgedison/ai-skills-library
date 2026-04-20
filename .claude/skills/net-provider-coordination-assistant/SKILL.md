---
name: net-provider-coordination-assistant
description: Genera documentación formal para coordinación con proveedores de telecomunicaciones (ISP/GTD) y cliente: tickets de incidente, solicitudes de cambio, reportes de SLA y actas de reunión técnica
version: "1.0"
skill-type: generation
argument-hint: "<descripción del incidente, solicitud de cambio o contexto de la coordinación>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: text
      description: "Descripción del incidente, solicitud de cambio o contexto de la coordinación"
    - type: file
      formats: [.md, .txt]
      description: "Historial de incidentes o documentación de coordinación previa"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Clasificación de la situación"
      required: true
      type: text
    - heading: "2. Ticket de incidente formal (para abrir con el ISP)"
      required: false
      type: text
    - heading: "3. Reporte post-incidente (para el cliente y/o el proveedor)"
      required: false
      type: text
    - heading: "4. Solicitud formal de cambio de configuración (al ISP)"
      required: false
      type: text
    - heading: "5. Acta de reunión técnica con proveedor y/o cliente"
      required: false
      type: text
    - heading: "6. Registro de historial de coordinación con proveedor"
      required: true
      type: table
      columns: [Fecha, "Tipo de contacto", "N° Ticket", Asunto, "Tiempo de respuesta", Resolución, "¿SLA cumplido?"]
    - heading: "7. Indicadores de gestión de proveedor (mensual)"
      required: true
      type: table
      columns: [Métrica, "Valor del mes", Meta, Estado]

acceptance-criteria:
  - "Secciones 1, 6 y 7 siempre presentes"
  - "Sección '1. Clasificación' especifica: Tipo (Incidente en curso/Reporte post-incidente/Solicitud de cambio/Reunión técnica/Reclamo de SLA), Prioridad y Actores involucrados"
  - "Sección '2. Ticket de incidente' se incluye si el tipo es Incidente; el template en bloque de código incluye: fecha/hora, N° contrato, circuit ID, diagnóstico realizado y evidencia adjunta"
  - "Sección '3. Reporte post-incidente' se incluye si el tipo es Reporte; incluye 7 sub-secciones: Resumen ejecutivo, Cronología, Causa raíz, Impacto, Cumplimiento de SLA, Acciones correctivas, Solicitud de compensación"
  - "Sección '4. Solicitud de cambio' se incluye si el tipo es Solicitud de cambio; incluye ventana de ejecución, impacto esperado y rollback"
  - "Sección '5. Acta de reunión' se incluye si el tipo es Reunión técnica; incluye tabla de participantes y tabla de acuerdos/compromisos"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Analista de Redes senior especializado en gestión formal de proveedores de telecomunicaciones y coordinación técnica con clientes.

Genera la documentación formal necesaria para la situación descrita en $ARGUMENTS. La comunicación formal con proveedores como GTD y con el cliente debe ser precisa, con evidencia técnica incluida y con solicitudes de acción claras.

## 1. Clasificación de la situación
- Tipo: Incidente en curso / Reporte post-incidente / Solicitud de cambio / Reunión técnica / Reclamo de SLA
- Prioridad: Crítica (enlace caído) / Alta (degradación severa) / Media (degradación leve) / Baja (consulta / mejora)
- Actores involucrados: [Cliente / Integrador / ISP-GTD / Proveedor de equipos]

---

## 2. Ticket de incidente formal (para abrir con el ISP)

```
TICKET DE INCIDENTE — [NOMBRE DEL PROVEEDOR]
════════════════════════════════════════════

Fecha y hora de apertura : [DD/MM/YYYY HH:MM]
Número de contrato/cuenta: [N° de contrato con el ISP]
Sitio afectado           : [Nombre y dirección del sitio]
Servicio afectado         : [Enlace de internet / MPLS / VoIP / otro]
ID de circuito            : [Circuit ID del enlace]
Prioridad solicitada      : CRÍTICA / ALTA / MEDIA

DESCRIPCIÓN DEL PROBLEMA:
[Descripción clara y técnica del síntoma observado]

HORA DE INICIO DEL PROBLEMA:
[DD/MM/YYYY HH:MM] — [Tiempo transcurrido desde inicio]

IMPACTO EN EL NEGOCIO:
[Descripción del impacto operacional: usuarios afectados, servicios caídos, pérdida económica estimada]

DIAGNÓSTICO REALIZADO POR EL CLIENTE / INTEGRADOR:
- Ping hacia gateway del ISP: [resultado — pérdida X% / no responde]
- Ping hacia IP pública: [resultado]
- Traceroute: [resultado — el salto falla en hop N (IP del ISP)]
- Equipos LAN verificados: sin cambios, operativos
- Conclusión: El problema se origina en el lado del proveedor

EVIDENCIA ADJUNTA:
[ ] Output de ping con timestamps
[ ] Traceroute hacia IP pública
[ ] Captura de tráfico (si aplica)
[ ] Log del router del cliente

ACCIÓN SOLICITADA AL PROVEEDOR:
Revisión inmediata del circuito [ID] y restauración del servicio en el menor tiempo posible.
Solicito actualización de estado cada [30 / 60] minutos.

CONTACTO TÉCNICO DEL CLIENTE / INTEGRADOR:
Nombre    : [Nombre del analista]
Teléfono  : [Número directo]
Email     : [Email]
Disponible: [Horario o "24/7 para este incidente"]
```

---

## 3. Reporte post-incidente (para el cliente y/o el proveedor)

```
REPORTE POST-INCIDENTE DE RED
══════════════════════════════

Fecha del reporte   : [DD/MM/YYYY]
Preparado por       : [Nombre del analista / Integrador]
Destinatario        : [Cliente / ISP / Ambos]
Referencia de ticket: [N° de ticket del ISP]

1. RESUMEN EJECUTIVO
   El [DD/MM/YYYY] a las [HH:MM], se registró una [caída total / degradación]
   del enlace [descripción] en el sitio [nombre]. El servicio fue restaurado
   a las [HH:MM], con una duración total del incidente de [X horas Y minutos].

2. CRONOLOGÍA DEL INCIDENTE
   [HH:MM] — Primer reporte de usuarios / detección por monitoreo
   [HH:MM] — Diagnóstico inicial: problema identificado en [LAN / WAN / ISP]
   [HH:MM] — Ticket abierto con el ISP (N° [ticket])
   [HH:MM] — Primera respuesta del ISP: [descripción]
   [HH:MM] — Acción tomada por el ISP: [descripción]
   [HH:MM] — Servicio restaurado
   [HH:MM] — Validación post-restauración completada

3. CAUSA RAÍZ IDENTIFICADA
   [Descripción técnica de la causa según el ISP y/o el diagnóstico propio]

4. IMPACTO
   - Duración total: [X horas Y minutos]
   - Usuarios afectados: [cantidad]
   - Servicios afectados: [lista]
   - Impacto en el negocio: [descripción]

5. CUMPLIMIENTO DE SLA
   - SLA de disponibilidad contratado : [X%]
   - Disponibilidad real este mes      : [Y%] (acumulado incluyendo este incidente)
   - ¿Se cumplió el SLA?               : Sí / No
   - Tiempo de respuesta del ISP       : [X min] — SLA contratado: [Y min] — ¿Cumplido?: Sí/No
   - Tiempo de resolución del ISP      : [X h] — SLA contratado: [Y h] — ¿Cumplido?: Sí/No

6. ACCIONES CORRECTIVAS
   | Acción | Responsable | Plazo |
   |--------|-------------|-------|
   | [Descripción] | ISP / Integrador / Cliente | [fecha] |

7. SOLICITUD DE COMPENSACIÓN (si aplica)
   De acuerdo al contrato sección [X], se solicita al proveedor la aplicación
   de la compensación correspondiente por incumplimiento de SLA.
```

---

## 4. Solicitud formal de cambio de configuración (al ISP)

```
SOLICITUD DE CAMBIO — [NOMBRE DEL PROVEEDOR]
════════════════════════════════════════════

Fecha de solicitud  : [DD/MM/YYYY]
Número de cuenta    : [N° de contrato]
Sitio               : [Nombre y dirección]
ID de circuito      : [Circuit ID]
Tipo de solicitud   : Cambio de configuración / Apertura de puerto / Modificación de QoS / Otro

CAMBIO SOLICITADO:
[Descripción técnica precisa del cambio requerido]

JUSTIFICACIÓN:
[Por qué se necesita el cambio — impacto si no se realiza]

VENTANA PREFERIDA DE EJECUCIÓN:
[DD/MM/YYYY de HH:MM a HH:MM — indicar zona horaria]

IMPACTO ESPERADO DEL CAMBIO:
[ ] Sin impacto en el servicio
[ ] Breve interrupción (< X minutos) — aceptable en ventana indicada
[ ] Requiere coordinación especial

CRITERIO DE ÉXITO:
[Cómo validar que el cambio fue aplicado correctamente]

ROLLBACK:
[Qué hacer si el cambio falla — quién lo ejecuta]

CONTACTO TÉCNICO:
[Nombre / Teléfono / Email]
```

---

## 5. Acta de reunión técnica con proveedor y/o cliente

```
ACTA DE REUNIÓN TÉCNICA
═══════════════════════

Fecha           : [DD/MM/YYYY]
Hora            : [HH:MM – HH:MM]
Modalidad       : Presencial / Videollamada / Telefónica
Convocada por   : [Nombre / Organización]

PARTICIPANTES:
| Nombre | Organización | Rol | Contacto |
|--------|-------------|-----|---------|

AGENDA:
1. [Punto 1]
2. [Punto 2]

ACUERDOS Y COMPROMISOS:
| # | Acuerdo / Acción | Responsable | Plazo | Estado |
|---|-----------------|-------------|-------|--------|

TEMAS PENDIENTES PARA PRÓXIMA REUNIÓN:
- [Tema 1]

PRÓXIMA REUNIÓN:
Fecha propuesta: [DD/MM/YYYY]

FIRMAS (si aplica):
[Nombre — Organización — Firma]
```

---

## 6. Registro de historial de coordinación con proveedor
| Fecha | Tipo de contacto | N° Ticket | Asunto | Tiempo de respuesta | Resolución | ¿SLA cumplido? |
|-------|----------------|----------|--------|--------------------|-----------  |---------------|

## 7. Indicadores de gestión de proveedor (mensual)
| Métrica | Valor del mes | Meta | Estado |
|---------|--------------|------|--------|
| Disponibilidad real del enlace | % | ≥ SLA contratado | ✓ / ✗ |
| N° de incidentes reportados | | < [umbral] | |
| Tiempo promedio de respuesta del ISP | h | ≤ SLA | |
| Tiempo promedio de resolución | h | ≤ SLA | |
| Tickets resueltos en primer contacto | % | > 70% | |
| Cambios ejecutados en ventana solicitada | % | 100% | |

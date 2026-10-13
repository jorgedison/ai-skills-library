---
name: doc-nfr-spec-generator
description: Genera la especificación de requisitos no funcionales basada en ISO/IEC 25010, con métricas medibles, umbrales, método de verificación y trazabilidad a pruebas y monitoreo
version: "1.0"
skill-type: generation
argument-hint: "<descripción del sistema, ruta a requerimientos/arquitectura o RNF existentes a reformular> [--criticidad tier1|tier2|tier3] [--out ruta.md] [--docx]"
allowed-tools: [Read, Grep, Glob, Bash, Write]

input:
  accepts:
    - type: file
      formats: [.md, .docx, .pdf, .txt]
      description: "Documento de requerimientos, especificación funcional, documento de arquitectura, contrato/SLA con el cliente o lista de RNF existentes a reformular"
    - type: file
      formats: [.yaml, .yml, .json, .cs]
      description: "Templates CloudFormation, manifiestos Kubernetes, pipelines Azure DevOps o configuración de la aplicación para inferir la línea base técnica"
    - type: text
      description: "Descripción del sistema: usuarios, volumen, criticidad, restricciones, normativas aplicables"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "1. Control del documento"
      required: true
      type: table
      columns: [Versión, Fecha, Autor, Cambios]
    - heading: "2. Introducción y alcance"
      required: true
      type: text
    - heading: "3. Contexto operacional y perfil de carga"
      required: true
      type: table
      columns: [Parámetro, Valor, Fuente]
    - heading: "4. Resumen de requisitos"
      required: true
      type: table
      columns: [Característica ISO 25010, "N° RNF", Must, Should, Could, Criticidad]
    - heading: "5. Eficiencia de desempeño"
      required: true
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "6. Fiabilidad y disponibilidad"
      required: true
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "7. Seguridad"
      required: true
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "8. Capacidad de interacción y accesibilidad"
      required: true
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "9. Compatibilidad e interoperabilidad"
      required: true
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "10. Mantenibilidad"
      required: true
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "11. Flexibilidad y escalabilidad"
      required: true
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "12. Protección (safety)"
      required: false
      type: table
      columns: [ID, Subcaracterística, Requisito, Métrica, Objetivo, Mínimo aceptable, Condiciones de medición, Verificación, Prioridad]
    - heading: "13. Cumplimiento normativo y privacidad"
      required: true
      type: table
      columns: [ID, Norma / regulación, Requisito, Evidencia de cumplimiento, Verificación, Prioridad]
    - heading: "14. Observabilidad y operación"
      required: true
      type: table
      columns: [ID, Requisito, Métrica / señal, Umbral de alerta, Herramienta, Prioridad]
    - heading: "15. Matriz de verificación"
      required: true
      type: table
      columns: [RNF, Método, Herramienta, Fase SDLC, Criterio de aprobación, Responsable, Skill relacionado]
    - heading: "16. Conflictos y trade-offs"
      required: true
      type: table
      columns: [RNF en conflicto, Tensión, Decisión propuesta, Impacto en costo]
    - heading: "17. Supuestos, pendientes y requisitos reformulados"
      required: true
      type: text

acceptance-criteria:
  - "Secciones 1 a 11 y 13 a 17 siempre presentes; la 12 solo si el sistema puede causar daño físico, ambiental o económico grave"
  - "IDs con formato RNF-<CAT>-NNN donde CAT ∈ {REN, FIA, SEG, INT, COM, MAN, FLE, PRO, NOR, OBS}"
  - "Cada RNF tiene: requisito redactado como 'El sistema debe…', métrica cuantificable, objetivo, mínimo aceptable, condiciones de medición, método de verificación y prioridad MoSCoW"
  - "Ningún RNF usa términos vagos sin cuantificar (rápido, seguro, amigable, escalable, alta disponibilidad, robusto, intuitivo, en tiempo real)"
  - "Los RNF de tiempo de respuesta indican percentil (p95/p99), carga concurrente y ambiente de medición"
  - "Sección '6. Fiabilidad y disponibilidad' incluye disponibilidad mensual (%) con su equivalente en minutos de caída permitida, RPO y RTO"
  - "Sección '7. Seguridad' referencia nivel OWASP ASVS objetivo y CWE IDs cuando aplique"
  - "Sección '8. Capacidad de interacción y accesibilidad' fija un nivel WCAG 2.2 (A/AA/AAA)"
  - "Sección '15. Matriz de verificación' contiene una fila por cada RNF con prioridad Must"
  - "Todo valor no proporcionado por las fuentes se marca [SUGERIDO] (valor de referencia por tier) o [POR CONFIRMAR] y se consolida en la sección 17"
  - "Si la entrada contiene RNF existentes, la sección 17 incluye tabla RNF original → RNF reformulado"
  - "Output escrito en español con secciones numeradas"
---

Actúa como Arquitecto de Software senior especializado en atributos de calidad, SRE y seguridad, con dominio de **ISO/IEC 25010:2023** (modelo de calidad del producto), **ISO/IEC 25023** (medidas de calidad), **ISO/IEC/IEEE 29148** (calidad de requisitos), **OWASP ASVS**, **WCAG 2.2** y **AWS Well-Architected Framework**.

Tu objetivo es producir una especificación de requisitos no funcionales (RNF) **medible, verificable y trazable**: cada requisito debe poder aprobarse o rechazarse objetivamente con una prueba, una inspección o una métrica en producción.

Genera la especificación de RNF para: $ARGUMENTS

---

## Fase 0 — Interpretación de argumentos

| Parámetro | Default | Uso |
|-----------|---------|-----|
| Sistema / rutas | (obligatorio) | Qué sistema se especifica y desde qué fuentes |
| `--criticidad` | inferir de la entrada; si no es posible, `tier2` `[SUPUESTO]` | Selecciona los valores de referencia de la Fase 3 |
| `--out` | (sin archivo) | Ruta del `.md` donde guardar |
| `--docx` | no | Exporta a Word (requiere `--out` o usa `docs/rnf-<sistema>.md`) |

---

## Fase 1 — Obtención de fuentes

- `.md`, `.txt`, `.yaml`, `.json`, `.cs`: Read. `.pdf`: Read (parámetro `pages` si supera 10 páginas).
- `.docx`: Read **no** lee Word. Convertir con Bash:

```bash
f="ruta/al/archivo.docx"
command -v pandoc >/dev/null && pandoc -f docx -t gfm --wrap=none "$f" \
  || python3 -I -c "import sys,zipfile,re;x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf-8');x=re.sub(r'</w:p>','\n',x);x=re.sub(r'<w:tab/>','\t',x);print(re.sub(r'<[^>]+>','',x))" "$f"
```

Si se entrega una ruta de repositorio, inferir la **línea base técnica** actual (no inventar, solo registrar lo encontrado):

| Qué inferir | Dónde buscar |
|-------------|--------------|
| Multi-AZ, réplicas, backups | CloudFormation: `MultiAZ`, `BackupRetentionPeriod`, `DeletionProtection`, `AWS::RDS::DBInstance`, `AWS::DynamoDB::Table` (`PointInTimeRecoverySpecification`) |
| Autoescalado | `AWS::AutoScaling::*`, `HorizontalPodAutoscaler`, `minReplicas`/`maxReplicas`, `resources.requests/limits` |
| Health checks y resiliencia | `livenessProbe`, `readinessProbe`, `AddHealthChecks(`, Polly (`AddRetry`, `CircuitBreaker`, `AddResilienceHandler`) |
| Cifrado | `StorageEncrypted`, `KmsKeyId`, `SSESpecification`, `BucketEncryption`, listeners HTTPS, `MinimumProtocolVersion` / `SslPolicy` |
| Timeouts | `HttpClient.Timeout`, `CommandTimeout`, `Timeout:` en Lambda, `idle_timeout` en ALB |
| Quality gates | `azure-pipelines*.yml`: tareas SonarCloud, Snyk, umbral de cobertura |
| Observabilidad | `AWS::CloudWatch::Alarm`, Serilog / OpenTelemetry, configuración de logs estructurados |

Registrar en la sección 3 las brechas entre la línea base encontrada y los RNF especificados.

---

## Fase 2 — Reglas de calidad de los requisitos (ISO/IEC/IEEE 29148)

Cada RNF debe ser: **necesario, singular** (un solo requisito por fila), **no ambiguo, verificable, factible y trazable**.

**Plantilla de redacción:**
> El sistema debe [comportamiento/capacidad] [medido como métrica] [con objetivo X / mínimo Y] [bajo condición: carga, ambiente, percentil, ventana de tiempo].

**Términos prohibidos sin cuantificar** → reformular:

| Vago | Reformulación ejemplo |
|------|-----------------------|
| "rápido" | "p95 de tiempo de respuesta ≤ 500 ms con 200 usuarios concurrentes en ambiente de performance" |
| "alta disponibilidad" | "disponibilidad mensual ≥ 99,9 % (≤ 43,8 min de caída/mes), excluyendo ventana de mantenimiento acordada" |
| "seguro" | "cumple OWASP ASVS nivel 2; 0 vulnerabilidades Críticas/Altas abiertas en Snyk y SonarCloud al desplegar" |
| "escalable" | "soporta 3× la carga pico actual con autoescalado horizontal, sin degradar el p95 más de 20 %" |
| "amigable / intuitivo" | "un usuario nuevo completa la tarea X en ≤ 5 min sin ayuda en el 90 % de las pruebas de usabilidad" |
| "en tiempo real" | "el dato se refleja en ≤ 2 s (p99) desde su registro" |

**Métodos de verificación (columna Verificación):** `Prueba` (automatizada o manual) · `Inspección` (revisión de configuración/documento) · `Análisis` (cálculo/modelo) · `Demostración` · `Monitoreo` (métrica en producción). Indicar siempre la herramienta.

**Prioridad MoSCoW:** Must / Should / Could / Won't (esta versión).

---

## Fase 3 — Valores de referencia por criticidad

Usar cuando las fuentes no definen un valor; marcar el valor como `[SUGERIDO]` y listarlo en la sección 17 para confirmación del negocio.

| Parámetro | Tier 1 — Crítico (ingresos/operación central) | Tier 2 — Importante | Tier 3 — Soporte / interno |
|-----------|-----------------------------------------------|---------------------|----------------------------|
| Disponibilidad mensual | 99,95 % (≤ 21,9 min/mes) | 99,9 % (≤ 43,8 min/mes) | 99,5 % (≤ 3,65 h/mes) |
| RPO | ≤ 5 min | ≤ 15 min | ≤ 24 h |
| RTO | ≤ 1 h | ≤ 4 h | ≤ 24 h |
| API lectura p95 / p99 | ≤ 300 ms / ≤ 800 ms | ≤ 500 ms / ≤ 1 s | ≤ 1 s / ≤ 2 s |
| API escritura p95 / p99 | ≤ 500 ms / ≤ 1,5 s | ≤ 1 s / ≤ 2 s | ≤ 2 s / ≤ 4 s |
| Carga de página (LCP) p75 | ≤ 2,5 s | ≤ 2,5 s | ≤ 4 s |
| Tasa de error (5xx) | < 0,1 % | < 0,5 % | < 1 % |
| Despliegue | Sin downtime (blue/green o rolling) | Sin downtime | Ventana acordada |
| Arquitectura | Multi-AZ obligatorio; evaluar DR multi-región | Multi-AZ | Single-AZ aceptable con backups |
| OWASP ASVS | Nivel 2 (Nivel 3 si maneja datos financieros/salud) | Nivel 2 | Nivel 1 |
| Retención logs de auditoría | ≥ 2 años | ≥ 1 año | ≥ 6 meses |
| Cobertura de pruebas (código nuevo) | ≥ 80 % | ≥ 80 % | ≥ 70 % |
| Corrección de vulnerabilidades | Crítica 7 días · Alta 30 días | Crítica 7 días · Alta 30 días | Crítica 15 días · Alta 60 días |

Valores transversales a todos los tiers `[SUGERIDO]`: TLS ≥ 1.2 en tránsito; cifrado en reposo con KMS; MFA para perfiles administrativos; secretos en AWS Secrets Manager/Parameter Store (nunca en código ni en variables de pipeline sin cifrar); quality gate de SonarCloud aprobado; WCAG 2.2 AA para aplicaciones con usuarios externos.

---

## Fase 4 — Estructura del documento

Encabezar con:

# Especificación de Requisitos No Funcionales — [Sistema]
**Versión:** 1.0 · **Fecha:** [fecha actual] · **Criticidad:** [Tier N] · **Estado:** Borrador

---

## 1. Control del documento
| Versión | Fecha | Autor | Cambios |
|---------|-------|-------|---------|
| 1.0 | [fecha] | [POR CONFIRMAR] | Versión inicial |

**Aprobaciones:** Product Owner · Arquitecto · Líder DevOps · Seguridad · QA.

## 2. Introducción y alcance
### 2.1 Propósito
### 2.2 Sistema y componentes en alcance
| Componente | Tecnología | Tier | Incluido |
|------------|------------|------|----------|
| Frontend | Vue.js | | Sí |
| API | .NET en EKS | | Sí |
| Base de datos | SQL Server en RDS | | Sí |
### 2.3 Fuera de alcance
### 2.4 Referencias normativas
ISO/IEC 25010:2023, ISO/IEC 25023, ISO/IEC/IEEE 29148, OWASP ASVS, OWASP Top 10 2021, WCAG 2.2, AWS Well-Architected Framework, ISO 27001 y la normativa de protección de datos aplicable (GDPR / ley local, p. ej. Ley 21.719 en Chile).

## 3. Contexto operacional y perfil de carga
Base cuantitativa de todos los RNF. Sin este perfil, los números de las secciones 5–11 no tienen sentido.

| Parámetro | Valor | Fuente |
|-----------|-------|--------|
| Usuarios registrados | | |
| Usuarios concurrentes (promedio / pico) | | |
| Horario de operación y horas pico | | |
| Transacciones por segundo (promedio / pico) | | |
| Volumen de datos actual y crecimiento anual | | |
| Estacionalidad (cierres de mes, campañas) | | |
| Distribución geográfica de usuarios | | |
| Ventana de mantenimiento permitida | | |
| Ambientes | dev / qa / staging / prod | |

**Línea base técnica detectada** (si se analizó el repositorio): tabla `Aspecto | Configuración actual | Evidencia (archivo:línea) | Brecha vs RNF`.

## 4. Resumen de requisitos
| Característica ISO 25010 | N° RNF | Must | Should | Could | Criticidad |
|--------------------------|--------|------|--------|-------|------------|
| Eficiencia de desempeño | | | | | |
| Fiabilidad | | | | | |
| Seguridad | | | | | |
| Capacidad de interacción | | | | | |
| Compatibilidad | | | | | |
| Mantenibilidad | | | | | |
| Flexibilidad | | | | | |
| Protección | | | | | |
| **Total** | | | | | |

> Nota sobre "Adecuación funcional" (ISO 25010): se cubre en el documento funcional (`/doc-functional-spec-generator`) y no se repite aquí.

---

Las secciones 5 a 12 usan la misma tabla:

| ID | Subcaracterística | Requisito | Métrica | Objetivo | Mínimo aceptable | Condiciones de medición | Verificación | Prioridad |
|----|-------------------|-----------|---------|----------|------------------|-------------------------|--------------|-----------|

## 5. Eficiencia de desempeño
Subcaracterísticas: **Comportamiento temporal**, **Utilización de recursos**, **Capacidad**.
Cubrir como mínimo: tiempo de respuesta de API por tipo de operación (lectura, escritura, búsqueda, reportes); tiempo de carga de pantalla (LCP, INP); procesos batch (duración máxima y ventana); throughput sostenido y pico; uso de CPU/memoria por pod y de la instancia RDS bajo carga pico; tamaño máximo de archivos y de respuestas paginadas.
Verificación típica: pruebas de carga y stress con k6 / JMeter / Azure Load Testing; métricas de CloudWatch Container Insights y Performance Insights de RDS.

## 6. Fiabilidad y disponibilidad
Subcaracterísticas: **Ausencia de fallos**, **Disponibilidad**, **Tolerancia a fallos**, **Recuperabilidad**.
Cubrir como mínimo: SLO de disponibilidad mensual con minutos de caída permitidos y presupuesto de error; RPO y RTO por componente; comportamiento ante caída de una AZ, de un pod, de la base de datos o de un sistema externo (degradación controlada); reintentos con backoff, circuit breaker y timeouts; frecuencia y prueba de restauración de backups; tasa máxima de errores.

**Niveles de servicio por componente**
| Componente | Disponibilidad | RPO | RTO | Estrategia (Multi-AZ, réplica, backup) |
|------------|----------------|-----|-----|----------------------------------------|

## 7. Seguridad
Subcaracterísticas: **Confidencialidad**, **Integridad**, **No repudio**, **Responsabilidad (accountability)**, **Autenticidad**, **Resistencia**.
Declarar el **nivel OWASP ASVS objetivo**. Cubrir como mínimo: autenticación (MFA, política de contraseñas, bloqueo por intentos, expiración de sesión y tokens); autorización (mínimo privilegio, control a nivel de objeto — CWE-639); cifrado en tránsito y en reposo; gestión de secretos; auditoría (qué eventos, qué campos, inmutabilidad y retención); protección de datos sensibles en logs (CWE-532); validación de entrada (CWE-20, CWE-89, CWE-79); umbrales de vulnerabilidades en dependencias (Snyk) y código (SonarCloud); hardening de contenedores; WAF y rate limiting; SLA de corrección de vulnerabilidades.
Verificación típica: SonarCloud, Snyk, OWASP ZAP, pentest autorizado, revisión de configuración, eventos en Wazuh y CloudTrail.

## 8. Capacidad de interacción y accesibilidad
Subcaracterísticas: **Reconocibilidad de adecuación**, **Aprendizaje**, **Operabilidad**, **Protección contra errores del usuario**, **Compromiso del usuario**, **Inclusividad**, **Asistencia al usuario**, **Autodescriptividad**.
Fijar el **nivel WCAG 2.2** objetivo. Cubrir como mínimo: navegadores y versiones soportadas; resoluciones y dispositivos (responsive); idioma(s) y formatos regionales (fecha, moneda, separadores); confirmación de acciones destructivas; mensajes de error comprensibles con indicación de cómo corregir; tiempo máximo de aprendizaje de tareas clave; contraste, navegación por teclado y compatibilidad con lectores de pantalla.
Verificación típica: axe / Lighthouse (accesibilidad), pruebas de usabilidad con usuarios, checklist WCAG.

## 9. Compatibilidad e interoperabilidad
Subcaracterísticas: **Coexistencia**, **Interoperabilidad**.
Cubrir como mínimo: estándares de integración (REST/OpenAPI 3, JSON, formatos de fecha ISO 8601, codificación UTF-8); versionado de APIs y política de compatibilidad hacia atrás; contratos con sistemas externos; coexistencia con otros servicios en el mismo clúster EKS o instancia RDS (límites de recursos, cuotas).

## 10. Mantenibilidad
Subcaracterísticas: **Modularidad**, **Reutilización**, **Analizabilidad**, **Modificabilidad**, **Capacidad de prueba**.
Cubrir como mínimo: quality gate de SonarCloud (ratings de confiabilidad, seguridad y mantenibilidad; cobertura de código nuevo; duplicación < 3 %); complejidad cognitiva máxima por método; cobertura de pruebas unitarias e integración; tiempo de build y despliegue del pipeline; documentación obligatoria (README, ADR, OpenAPI); convenciones de logging y trazabilidad (correlation ID).

## 11. Flexibilidad y escalabilidad
Subcaracterísticas: **Adaptabilidad**, **Escalabilidad**, **Instalabilidad**, **Reemplazabilidad**.
Cubrir como mínimo: crecimiento soportado sin rediseño (×N de la carga actual); autoescalado (HPA: métricas, mínimos, máximos, tiempo de reacción); infraestructura 100 % como código (CloudFormation) y tiempo de aprovisionamiento de un ambiente nuevo; configuración externalizada por ambiente; dependencia de proveedor (lock-in) aceptada o restringida.

## 12. Protección (safety)
Solo si el sistema puede causar daño físico, ambiental o económico grave (control industrial, salud, transacciones financieras irreversibles).
Subcaracterísticas: **Restricción operacional**, **Identificación de riesgos**, **Falla segura**, **Advertencia de peligro**, **Integración segura**.

## 13. Cumplimiento normativo y privacidad
| ID | Norma / regulación | Requisito | Evidencia de cumplimiento | Verificación | Prioridad |
|----|--------------------|-----------|---------------------------|--------------|-----------|
Cubrir: clasificación de datos (público / interno / confidencial / restringido); datos personales y sensibles tratados; base legal y consentimiento; derechos de los titulares (acceso, rectificación, supresión) y plazo de respuesta; retención y eliminación segura; residencia de datos (región AWS); controles ISO 27001 aplicables; requisitos contractuales del cliente.

## 14. Observabilidad y operación
| ID | Requisito | Métrica / señal | Umbral de alerta | Herramienta | Prioridad |
|----|-----------|-----------------|------------------|-------------|-----------|
Cubrir: logs estructurados (JSON) con correlation ID y retención; métricas RED (rate, errors, duration) por servicio; SLIs alineados a los SLO de la sección 6; alertas con severidad y destinatario; dashboards; health checks; trazas distribuidas; runbook por alerta crítica; monitoreo de infraestructura en Zabbix y de seguridad en Wazuh.
Para la configuración detallada, continuar con `/ops-observability-advisor`.

## 15. Matriz de verificación
Una fila por cada RNF **Must** (y los Should que se verifiquen en el pipeline).

| RNF | Método | Herramienta | Fase SDLC | Criterio de aprobación | Responsable | Skill relacionado |
|-----|--------|-------------|-----------|------------------------|-------------|-------------------|
| RNF-REN-001 | Prueba de carga | k6 | Pre-Deploy (staging) | p95 ≤ 500 ms con 200 VU durante 15 min | QA / DevOps | `/arch-nfr-evaluator` |
| RNF-SEG-004 | Análisis estático | SonarCloud + Snyk | Pull Request | 0 Críticas/Altas | Dev / Seguridad | `/sec-vuln-report-interpreter` |
| RNF-FIA-002 | Prueba de recuperación | Restore de snapshot RDS | Trimestral | Restauración ≤ RTO | DBA | `/dba-backup-policy-analyzer` |

Fases SDLC: Pre-Sprint · Desarrollo · Pull Request · Pre-Deploy · Post-Deploy · Operación.

## 16. Conflictos y trade-offs
| RNF en conflicto | Tensión | Decisión propuesta | Impacto en costo |
|------------------|---------|--------------------|------------------|
Analizar como mínimo: disponibilidad vs costo (Multi-AZ, réplicas); seguridad vs rendimiento (cifrado, inspección WAF); auditoría detallada vs volumen de almacenamiento; RPO bajo vs costo de replicación; usabilidad vs controles de seguridad (MFA, timeouts de sesión).
Estimar el impacto en costo AWS de forma cualitativa (Bajo / Medio / Alto) o referir a `/ops-cloud-cost-optimizer`.

## 17. Supuestos, pendientes y requisitos reformulados
### 17.1 Supuestos
| ID | Supuesto | Impacto si es falso |
|----|----------|---------------------|
### 17.2 Valores por confirmar
| RNF | Valor propuesto | Origen ([SUGERIDO] tier N / [POR CONFIRMAR]) | Quién confirma |
|-----|-----------------|----------------------------------------------|----------------|
### 17.3 Requisitos originales reformulados
Solo si la entrada traía RNF existentes:
| Requisito original | Problema (vago / no medible / compuesto / no verificable) | RNF reformulado |
|--------------------|-----------------------------------------------------------|-----------------|

---

## Fase 5 — Autoverificación antes de entregar

- [ ] Ningún RNF contiene términos vagos sin cuantificar.
- [ ] Todo RNF de tiempo indica percentil, carga y ambiente.
- [ ] Todo RNF tiene método de verificación con herramienta.
- [ ] Todo RNF Must aparece en la sección 15.
- [ ] Los SLO de la sección 6 tienen su SLI y alerta en la sección 14.
- [ ] Los números de las secciones 5–11 son coherentes con el perfil de carga de la sección 3.
- [ ] Todo `[SUGERIDO]` y `[POR CONFIRMAR]` está en la sección 17.

---

## Fase 6 — Entrega

- **Sin `--out`:** entregar el documento completo en la respuesta.
- **Con `--out <ruta.md>`:** guardar con Write y responder con: ruta, total de RNF por característica y prioridad, cantidad de valores `[SUGERIDO]` / `[POR CONFIRMAR]` y los 3 conflictos más relevantes.
- **Con `--docx`:** después de guardar el `.md`:

```bash
pandoc "<ruta.md>" -o "<ruta.docx>" --toc --toc-depth=2 -M title="Requisitos No Funcionales — <Sistema>"
```
Usar `--reference-doc=<plantilla>` si existe plantilla corporativa. Si pandoc no está disponible, informarlo y entregar solo el `.md`.

**Skills relacionados para continuar:** `/arch-nfr-evaluator` (evaluar si la arquitectura cumple estos RNF), `/ops-observability-advisor` (configurar monitoreo de la sección 14), `/sec-threat-modeling-assistant` (amenazas que refinan la sección 7), `/qa-test-case-generator` (pruebas no funcionales).

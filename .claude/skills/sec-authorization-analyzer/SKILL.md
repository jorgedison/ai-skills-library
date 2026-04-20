---
name: sec-authorization-analyzer
description: Detecta fallos de autorización, IDOR y escalamiento de privilegios en endpoints .NET y configuración de roles
version: "1.0"
skill-type: analysis
argument-hint: "<ruta a controllers, policies o configuración de autorización>"
allowed-tools: [Read, Bash, Grep, Glob]

input:
  accepts:
    - type: file
      formats: [.cs, .yaml, .json, .md]
      description: "Controllers, policies o configuración de autorización .NET"
    - type: text
      description: "Fragmento de código con lógica de autorización"
  required: true

output:
  language: es
  format: markdown
  sections:
    - heading: "Evalúa en .NET"
      required: true
      type: list
    - heading: "Detecta IDOR"
      required: true
      type: text
    - heading: "Detecta escalamiento de privilegios"
      required: true
      type: text
    - heading: "Matriz de endpoints vs roles"
      required: true
      type: table
      columns: [Endpoint, Método, Rol requerido, Estado, Observación]
    - heading: "Correcciones de código"
      required: false
      type: text

acceptance-criteria:
  - "Matriz de endpoints vs roles siempre presente"
  - "Cada fallo de IDOR incluye el patrón vulnerable y el código corregido"
  - "Output escrito en español"
---

Analiza los controles de autorización y detecta vulnerabilidades de acceso.

**Evalúa en .NET:**
- ¿Todos los endpoints tienen `[Authorize]`? ¿Alguno debería ser anónimo?
- ¿Policies definidas correctamente vs roles hardcodeados?
- ¿Claims-based authorization implementado donde aplica?
- ¿Resource-based authorization para acceso a recursos propios?

**Detecta IDOR:**
- ¿Endpoints que reciben IDs en URL sin validar propiedad del recurso?
  ```csharp
  // VULNERABLE: GET /api/orders/{id} sin verificar que id pertenece al usuario
  // SEGURO: valida order.UserId == currentUser.Id
  ```

**Detecta escalamiento de privilegios:**
- ¿Mass assignment en modelos que incluyen campos de rol o estado?
- ¿Endpoints administrativos sin restricción de rol?
- ¿Operaciones que cambian permisos sin validación adicional?

Genera: matriz de endpoints vs roles + código corregido para cada fallo.

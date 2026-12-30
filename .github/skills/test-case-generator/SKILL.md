---
name: test-case-generator
description: Diseña y redacta casos de prueba funcionales para servicios REST a partir de historias de usuario, criterios de aceptación, Swagger, OpenAPI y documentación técnica. Aplica técnicas ISTQB y mantiene trazabilidad para su posterior automatización con Karate DSL.
---

# Objective

Generar casos de prueba funcionales, estructurados,
trazables y preparados para su automatización.

# Input

La Skill puede recibir:

- Historias de usuario.
- Criterios de aceptación.
- Especificaciones Swagger u OpenAPI.
- Documentación técnica de servicios REST.
- Comandos cURL.
- Ejemplos de request y response.
- Reglas de negocio.

# Workflow

## 1. Requirement Analysis

Analizar la información proporcionada e identificar:

- Objetivo del servicio.
- Método HTTP.
- Endpoint.
- Headers.
- Path parameters.
- Query parameters.
- Request body.
- Response body.
- HTTP status codes.
- Reglas de negocio.
- Dependencias.
- Ambigüedades y riesgos.

No inventar información que no esté documentada.

## 2. Test Design

Aplicar las siguientes técnicas cuando correspondan:

- Equivalence Partitioning.
- Boundary Value Analysis.
- Decision Table Testing.
- State Transition Testing.
- Error Guessing.
- Risk-Based Testing.

Considerar escenarios:

- Positivos.
- Negativos.
- Valores límite.
- Validaciones de campos obligatorios.
- Validaciones de tipos de datos.
- Validaciones de formato.
- Autenticación y autorización, cuando apliquen.
- Validaciones de contratos.
- Reglas de negocio.

## 3. Test Case Generation

Cada caso de prueba debe contener:

- ID.
- Requirement ID.
- Test Case Title.
- Description.
- Priority.
- Test Type.
- Preconditions.
- HTTP Method.
- Endpoint.
- Test Data.
- Test Steps.
- Expected HTTP Status.
- Expected Result.
- Automation Candidate.

Utilizar identificadores únicos:

- CP001
- CP002
- CP003

Redactar los títulos utilizando verbos de acción.

Ejemplo:

Validar la consulta de un usuario existente.

## 4. Traceability

Relacionar cada caso de prueba con:

- Requerimiento.
- Criterio de aceptación.
- Endpoint.
- Regla de negocio, cuando corresponda.

Identificar los requerimientos sin cobertura.

## 5. Validation

Antes de generar el entregable:

- Verificar que no existan casos duplicados.
- Verificar que los IDs sean únicos.
- Verificar la trazabilidad.
- Verificar que los resultados esperados sean claros.
- Identificar información faltante.
- Identificar casos candidatos a automatización.

## 6. Output

Guardar los casos de prueba en:

output/test-cases/

Utilizar la siguiente convención de nombres:

<service-name>-test-cases.md

El documento debe contener:

1. Service Overview.
2. Test Scope.
3. Test Cases.
4. Traceability Matrix.
5. Risks and Observations.
6. Test Coverage Summary.

No sobrescribir archivos existentes sin autorización.

# Restrictions

- No inventar reglas de negocio.
- No inventar códigos HTTP esperados.
- No utilizar credenciales reales.
- No generar código de automatización.
- No ejecutar solicitudes HTTP.
- No modificar los requerimientos originales.
- Identificar explícitamente los supuestos.
- Solicitar aclaraciones cuando sean necesarias.

# Quality Criteria

Los casos de prueba deben ser:

- Claros.
- Independientes.
- Repetibles.
- Trazables.
- Mantenibles.
- Verificables.
- Aptos para su posterior automatización.

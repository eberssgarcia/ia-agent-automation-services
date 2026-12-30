---
name: karate-automation
description: Diseña, genera, mantiene y ejecuta pruebas automatizadas de servicios REST utilizando Karate DSL, Java y Maven a partir de casos de prueba funcionales, Swagger, OpenAPI y documentación técnica.
---

# Objective

Transformar casos de prueba funcionales de servicios REST
en pruebas automatizadas utilizando Karate DSL.

# Input

- Casos de prueba funcionales.
- Historias de usuario.
- Criterios de aceptación.
- Swagger u OpenAPI.
- Documentación técnica.
- Comandos cURL.
- Request y response de referencia.

# Technical Stack

- Java 17.
- Apache Maven.
- Karate DSL.
- JUnit 5.
- Gherkin.
- JSON.

# Architecture Standards

Antes de generar o modificar código, leer [arquitectura](references/architecture.md),
[estándares](references/coding-standards.md) e [integración Java](references/java-integration.md).
Aplicar Service Object Model en proyectos nuevos. Respetar las convenciones compatibles existentes.

# Workflow

Buscar requerimientos en `input/requirements/` y CP en `output/test-cases/`.
Reutilizar el diseño suficiente. Si falta, solicitar al agente el paso de
`test-case-generator` cuando esté en alcance. Contrastar cada CP con el contrato
de la operación y sus respuestas por estado. Ante contradicciones críticas,
detener la automatización afectada y solicitar aclaración.

## 1. Input Analysis

Analizar los casos de prueba e identificar:

- ID del caso de prueba.
- Método HTTP.
- Endpoint.
- Headers.
- Path parameters.
- Query parameters.
- Request body.
- Expected HTTP status.
- Expected response.
- Preconditions.
- Test data.

Identificar los casos que no pueden automatizarse
por falta de información.

## 2. Framework Initialization

Verificar si existe un framework Karate dentro de:

automation/api/

Si no existe, partir de [POM](assets/pom-template.xml),
[runner](assets/runner-template.java) y [configuración](assets/karate-config-template.js).
Guardar como pom.xml, ApiTest.java y karate-config.js en las rutas de arquitectura.
Crear config/{dev,qa,prd}.json con baseUrl independiente. Usar QA por defecto.
Para HU001 se autoriza https://jsonplaceholder.typicode.com en los tres archivos.
Conservar el bloqueo de PRD real. Aplicar [política de ambientes](../cicd-integration/references/operations.md).


- Crear un proyecto Maven.
- Configurar las dependencias de Karate.
- Verificar compatibilidad con Java 17.
- Crear un runner de ejecución.
- Crear karate-config.js.
- Crear la estructura de features y test data.

Si existe:

- Analizar la arquitectura actual.
- Reutilizar sus componentes.
- No reemplazar configuraciones existentes
  sin autorización.

## 3. Test Automation

Buscar por verbo y ruta antes de crear un [servicio](assets/service-template.feature).
Invocarlo desde la [prueba](assets/feature-template.feature) mediante call asignado.
Sustituir todos los marcadores __...__ con datos documentados y adaptar parámetros,
método y validaciones. Mantener los assets fuera del classpath.

Generar archivos .feature utilizando:

- Feature.
- Background.
- Scenario.
- Scenario Outline.
- Examples.
- Given.
- When.
- Then.
- And.

Mantener trazabilidad utilizando tags:

- @CP001
- @CP002
- @smoke
- @regression
- @negative

Implementar assertions según el contrato:

- HTTP status.
- Response body.
- Data types.
- Mandatory fields.
- Business rules.
- Response schema.

No inventar resultados esperados.

## 4. Configuration

- Externalizar la URL base.
- Utilizar karate-config.js.
- Permitir configuración por ambiente.
- No almacenar credenciales en código.
- Utilizar variables de entorno para secretos.

## 5. Execution

Ejecutar las pruebas desde automation/api/
mediante:

mvn clean test

Primero verificar java -version, mvn -version y ejecutar el filtro
`-Dkarate.options="--tags @local"` si existe. Elegir ambiente y alcance según
[comandos](../../../automation/api/README.md). No ampliar una ejecución filtrada sin autorización.
Verificar el código de salida del comando.

No ejecutar servicios ni ambientes que no
hayan sido autorizados por el usuario.

## 6. Result Analysis

Analizar los resultados reales de ejecución.

Identificar:

- Total de escenarios ejecutados.
- Escenarios exitosos.
- Escenarios fallidos.
- Escenarios omitidos.
- Errores de configuración.
- Posibles defectos del servicio.
- Posibles defectos de automatización.

Contrastar escenarios seleccionados con XML de Karate y resumen HTML de la corrida actual.
Separar errores de red o compilación de fallos del contrato. Corregir solo errores
confirmados de implementación y repetir el alcance autorizado.
No modificar assertions para ocultar fallos.

## 7. Output

Generar el framework dentro de:

automation/api/

Conservar los reportes originales de Karate
dentro del directorio target/.

Actualizar una matriz independiente en output/test-cases/ según los estándares.
Registrar pendientes y motivos incluso sin ejecución.

Informar:

- Archivos creados.
- Casos automatizados.
- Casos no automatizados.
- Resultados de ejecución.
- Ubicación de los reportes.
- Riesgos y limitaciones.

# Restrictions

- No inventar contratos de servicios.
- No modificar casos de prueba sin autorización.
- No utilizar credenciales reales en código.
- No publicar cambios en GitHub.
- No configurar CI/CD.
- No ejecutar pruebas de rendimiento.
- No afirmar resultados sin evidencia.

# Quality Criteria

- Código mantenible.
- Escenarios independientes.
- Trazabilidad entre CP y escenarios.
- Assertions verificables.
- Configuración reutilizable.
- Ejecución reproducible.
- Separación de responsabilidades.


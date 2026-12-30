# api-qa-engineer-agent

El [Services Quality Engineer Agent](.github/agents/quality-engineer.agent.md)
coordina el diseño y la automatización de pruebas REST.

```mermaid
flowchart TD
  A[Services Quality Engineer Agent] -->|Falta diseño| G[test-case-generator]
  G --> C[Casos de prueba]
  A -->|Reutilizar| C
  C --> K[karate-automation] --> F[Framework Karate] --> M[Maven] --> R[Reportes]
  C --> T[Matriz de trazabilidad]
  R --> T
```

Para seguir el ejemplo, comparar [HU001](input/requirements/get-user.md),
[CP originales](output/test-cases/get-user-test-cases.md) y
[matriz](output/test-cases/get-user-automation.md). Los IDs vinculan cada expectativa con su escenario y evidencia.

La separación de responsabilidades permite cambiar una ruta en un único servicio SOM.
La ejecución usa datos conocidos, escenarios independientes y un hilo por defecto.
La disponibilidad de la API pública sigue siendo externa. La prueba local de
interoperabilidad Java usa valores aleatorios y verifica su formato.

Con Java 17 y Maven, ejecutar desde la raíz para comprobar Java sin invocar la API.

```sh
mvn -f automation/api/pom.xml clean test -Dkarate.options="--tags @local"
```

Consultar [orquestación](.github/agents/README.md), [composición y carga progresiva](.github/skills/README.md)
y [guía de ejecución](automation/api/README.md).

## Pruebas continuas parametrizadas

El [workflow diario](.github/workflows/daily-api-tests.yml) reutiliza el runner de HU001.
En Actions → Daily API tests → Run workflow elegir, por ejemplo, DEV y smoke.
La ejecución programada a las 13:00 de Perú usa QA y all salvo configuración explícita.
PRD solo admite ejecución manual contra la demostración autorizada.

[Configuración de ambientes, reportes y correo](.github/skills/cicd-integration/references/operations.md) · [Comandos Maven](automation/api/README.md)

El workflow en main ejecuta diariamente feature/develop. Los dos jobs usan la misma revisión. Configurar SMTP_TO en Secrets con el destinatario del informe diario.

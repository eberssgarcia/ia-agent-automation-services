# Arquitectura y límites de responsabilidad

[Volver al README](../README.md)

**Objetivo.** Seguir la evidencia desde un criterio de aceptación hasta el informe y localizar dónde cambiar una operación sin alterar las expectativas. Para reproducir el ejemplo usa el [entorno Java](getting-started.md).

## 1. Seguir las decisiones del agente

El [Custom Agent](../.github/agents/quality-engineer.agent.md) aporta rol, objetivo y límites al entorno que interpreta la solicitud. La orquestación consiste en elegir el siguiente paso según la información disponible. La composición de Skills usa archivos e identificadores compartidos para que cada procedimiento pueda ejecutarse de manera independiente.

1. Abre [HU001](../input/requirements/get-user.md). El agente contrasta método, ruta, datos y criterios. Ante una ambigüedad crítica pide aclaración.
2. Si faltan CP, `test-case-generator` diseña los casos sin invocar la API. Si ya existen, reutiliza el [documento de diseño](../output/test-cases/get-user-test-cases.md). En CP003, AC003 exige 404 para el ID 99999. El cuerpo de error permanece sin especificar.
3. `karate-automation` convierte el diseño en escenarios. La [matriz](../output/test-cases/get-user-automation.md) enlaza criterio, CP, escenario y resultado de una ejecución concreta. Revisar la matriz tras cambios forma parte del trabajo de QA. El workflow no escribe en Git.
4. `cicd-integration` guía la configuración del workflow que ejecuta la suite versionada. Se puede revisar esa configuración sin regenerar CP.

**Carga progresiva.** El entorno descubre `name` y `description`, carga el `SKILL.md` pertinente y lee las referencias o plantillas que requiere la tarea. Por ejemplo, al modificar Karate consulta sus [estándares](../.github/skills/karate-automation/references/coding-standards.md) antes de generar código. Una plantilla no entra en el classpath de pruebas.

## 2. Recorrer una prueba

```mermaid
sequenceDiagram
    participant J as ApiTest
    participant C as karate-config.js
    participant F as Escenario CP003
    participant S as Servicio get-user
    participant A as API REST
    J->>C: Resolver ambiente por escenario
    C-->>F: baseUrl y opciones HTTP
    J->>F: Ejecutar según tags
    F->>S: call con ids.missing
    S->>A: GET /users/99999
    A-->>S: Respuesta HTTP
    S-->>F: responseStatus y response
    F->>F: Comparar estado con 404
    F-->>J: Resultado del escenario
```

En esta adaptación del **Service Object Model**, cada operación concentra el transporte. Una modificación del path se hace en el servicio. Una modificación del contrato se evalúa con el CP y sus validaciones.

| Capa | Código | Responsabilidad |
|---|---|---|
| Ejecución | [ApiTest](../automation/api/src/test/java/com/qea/runners/ApiTest.java) | Surefire descubre un método JUnit. El runner descubre `classpath:features`, activa XML y exige al menos un escenario y cero fallos. |
| Configuración | [karate-config.js](../automation/api/src/test/resources/karate-config.js) | Ambiente, URL, cabeceras, límites de tiempo y redirecciones. |
| Funcional | [features/users](../automation/api/src/test/resources/features/users/get-user.feature) | Expresar CP, tags, llamadas y comprobaciones. |
| Transporte | [services/users](../automation/api/src/test/resources/services/users/get-user.feature) | Reutilizar la operación con `call` asignado. `@ignore` evita ejecución independiente. |
| Datos y contrato | [IDs](../automation/api/src/test/resources/test-data/users/ids.json) y [patrones](../automation/api/src/test/resources/schemas/users/user.json) | Entradas fijas y patrones Karate. CP002 permite atributos adicionales. |
| Extensión | [RandomUtils](../automation/api/src/test/java/com/qea/utils/RandomUtils.java) | Métodos estáticos accesibles con `Java.type('com.qea.utils.RandomUtils')`. La prueba local comprueba formatos sin introducir aleatoriedad en HU001. |

Desde la raíz puedes aislar la rama negativa.

```sh
mvn -f automation/api/pom.xml clean test "-Dkarate.options=--tags @CP003"
```

Comprueba que solo se ejecutó CP003. Fijar HTTP 200 dentro del servicio rompería el caso negativo. CP004 realiza dos llamadas independientes y compara las respuestas completas. Esa evidencia solo cubre el estado observable.

## 3. Separar ejecución y entrega

En local, Maven genera los reportes nativos. En CI, GitHub Actions inicia Maven, recoge los resultados y controla el envío. La ejecución programada funciona sin sesión del agente ni modelo de IA.

```mermaid
flowchart LR
  P[parameters] -->|SHA y selección| J[tests]
  J --> M[Maven y Karate]
  M --> X[XML y resumen de Karate]
  X --> G[generate_report.py]
  G --> Z[Artifact de Actions]
  G -->|Si corresponde| S[send_email.py]
```

Si falla Maven, revisa el paso original aunque se haya publicado un informe. El resultado del envío se comprueba por separado. Véanse [Actions](github-actions-setup.md), [Agent Skills](https://agentskills.io/specification), [agentes de VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-agents) y [Karate 1.5.1](https://github.com/karatelabs/karate/tree/v1.5.1).

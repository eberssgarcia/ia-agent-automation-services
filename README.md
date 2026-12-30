# Services Quality Engineer Agent

**Agentic Quality Engineering Framework**

Este proyecto conecta el requerimiento de una API REST con sus casos de prueba (CP), escenarios ejecutables y evidencias. Permite revisar qué se espera del servicio antes de automatizarlo y repetir las pruebas en cada ambiente sin volver a interpretar el requerimiento.

Para empezar, sigue la [instalación](docs/getting-started.md) o ejecuta el [ejemplo de HU001](input/requirements/get-user.md). La implementación completa está en `feature/develop`.

## Qué hace el agente

Un agente de IA interpreta un objetivo y elige herramientas según el contexto y los permisos disponibles. El [Custom Agent](.github/agents/quality-engineer.agent.md) configura ese comportamiento en un entorno compatible con GitHub Copilot. Cada **Agent Skill** reúne un procedimiento especializado y sus recursos. Separar los procedimientos permite reutilizar el diseño existente, ampliar una operación o ajustar CI sin repetir las demás etapas.

| Capacidad | Resultado que se puede revisar |
|---|---|
| Análisis de requisitos y diseño con [test-case-generator](.github/skills/test-case-generator/SKILL.md) | Criterios, ambigüedades y [CP de consulta de usuarios](output/test-cases/get-user-test-cases.md) |
| Automatización con [karate-automation](.github/skills/karate-automation/SKILL.md) | Escenarios por CP, servicio HTTP reutilizable (Service Object Model), datos, contrato e interoperabilidad Java |
| Pruebas continuas con [cicd-integration](.github/skills/cicd-integration/SKILL.md) | Selección de ambiente y tags, workflow manual y cada cinco minutos, informe HTML y correo SMTP |

**El equipo** aclara requisitos, revisa expectativas, autoriza destinos y configura credenciales. **El agente** puede proponer cambios, escribir archivos, invocar Maven con permiso y contrastar resultados con la [matriz de trazabilidad](output/test-cases/get-user-automation.md). **GitHub Actions** ejecuta el código versionado sin depender del agente conectado. Los filtros y las aserciones son deterministas. La disponibilidad de la API pública puede variar.

## Arquitectura

```mermaid
flowchart TD
  I[Entrada: requerimiento y contrato] --> A[Services Quality Engineer Agent]
  A -->|Falta diseño| G[test-case-generator]
  G --> C[Casos de prueba]
  A -->|Reutilizar| C
  C --> K[karate-automation] --> F[Framework Karate] --> M[Maven] --> R[Reportes]
  A -->|Pruebas continuas| D[cicd-integration]
  F --> D --> W[GitHub Actions]
  W -->|Ejecuta| M
  R -->|En CI| H[Informe HTML]
  H --> O[Artifact]
  H -->|Según evento| E[Correo SMTP]
  C --> T[Matriz de trazabilidad]
  R -->|Revisión de evidencia| T
```

## Inicio rápido

Con Git, JDK 17 y Maven en el PATH, ejecuta desde la carpeta donde quieras clonar. El último comando usa QA y la suite completa. Comprueba antes que `QA_BASE_URL` esté vacía o apunte a un servicio autorizado. Sin sobrescritura se realizan cinco GET a JSONPlaceholder.

```sh
git clone --branch feature/develop https://github.com/eberssgarcia/ia-agent-automation-services.git
cd ia-agent-automation-services
java -version
mvn -version
mvn -f automation/api/pom.xml clean test "-Dkarate.env=qa"
```

Abre `automation/api/target/karate-reports/karate-summary.html` en el navegador. El ejemplo incluye cuatro CP de HU001 y una comprobación Java. El resultado de Surefire agrupa los escenarios en un solo método.

### Elegir el alcance

Desde la raíz, elige **un** comando. Cada `clean` sustituye la evidencia local anterior.

```sh
# Solo interoperabilidad Java, sin invocar el servicio
mvn -f automation/api/pom.xml clean test "-Dkarate.options=--tags @local"
# All en QA por defecto
mvn -f automation/api/pom.xml clean test
# Smoke en DEV
mvn -f automation/api/pom.xml clean test "-Dkarate.env=dev" "-Dkarate.options=--tags @smoke"
# Regression en QA
mvn -f automation/api/pom.xml clean test "-Dkarate.env=qa" "-Dkarate.options=--tags @regression"
# Negative en QA
mvn -f automation/api/pom.xml clean test "-Dkarate.env=qa" "-Dkarate.options=--tags @negative"
# PRD manual, exclusivamente sobre la demostración
mvn -f automation/api/pom.xml clean test "-Dkarate.env=prd" "-Dkarate.options=--tags @smoke"
```

## Tecnologías

Las versiones locales identifican el entorno comprobado. El [POM](automation/api/pom.xml) fija la compilación y las dependencias del framework.

| Tecnología | Versión o referencia | Propósito | Cuándo se requiere |
|---|---|---|---|
| Java | JDK 17, Temurin 17 en CI | Compilar y ejecutar | Suite Maven |
| Maven | 3.10.3 local, sin wrapper | Dependencias y pruebas | Suite Maven |
| Karate DSL | 1.5.1 | HTTP, Gherkin y reportes | Dependencia de prueba |
| JUnit Jupiter / Surefire | 5.10.2 transitiva / 3.5.2 | Runner y descubrimiento | Maven los resuelve |
| Python | 3.15.3 local, `python3` del runner en CI | Parámetros, informes y SMTP | CI y utilidades, opcional para Maven |
| Git | 2.56.1 local | Clonado y revisiones | Flujo Git |
| GitHub / GitHub Actions | Servicio alojado, `ubuntu-latest` | Repositorio y pruebas continuas | CI remota |
| VS Code / Copilot | Sin versión fijada | Interacción con agente y Skills | Opcionales para ejecutar pruebas |

## Mapa del repositorio

| Ruta | Responsabilidad |
|---|---|
| [.github/agents/](.github/agents/README.md) | Rol, decisiones y límites del agente |
| [.github/skills/](.github/skills/README.md) | Procedimientos reutilizables, referencias y plantillas |
| [.github/workflows/](.github/workflows/daily-api-tests.yml) | Definición de Daily API tests |
| [automation/api/](automation/api/README.md) | Proyecto Maven, código Java, configuración y recursos Karate |
| [automation/ci/](automation/ci/) | Scripts Python, pruebas de CI y plantillas HTML |
| [input/](input/requirements/) | Historias y contratos de entrada |
| [output/](output/test-cases/) | CP y matrices versionables |
| [docs/](docs/) | Guías de instalación, operación y mantenimiento |

## Pruebas continuas

En **Actions → Daily API tests → Run workflow** selecciona `feature/develop`, un ambiente y una suite. Por ejemplo, DEV y `smoke` ejecutan CP001. El cron de `main` solicita una ejecución **cada cinco minutos** sobre `feature/develop`. Usa QA y `all` por defecto. PRD queda excluido de la programación.

GitHub puede retrasar u omitir eventos. Con 288 turnos programados al día, cada informe generado puede producir un correo.

El resumen del run permite descargar un ZIP con el informe agregado. El envío por correo se intenta cuando hay informe y la ejecución es programada o `EMAIL_ENABLED=true`. El [procedimiento de Actions](docs/github-actions-setup.md) detalla permisos, filtros y retención.

## Índice de documentación

- [Instalar y comprobar el entorno](docs/getting-started.md)
- [Comprender la arquitectura](docs/architecture.md)
- [Configurar ambientes y proteger PRD](docs/environments.md)
- [Ejecutar pruebas e interpretar reportes](docs/test-execution.md)
- [Configurar GitHub Actions](docs/github-actions-setup.md)
- [Configurar Gmail y rotar credenciales](docs/gmail-smtp-setup.md)
- [Diagnosticar problemas](docs/troubleshooting.md)
- [Mantener el repositorio y revisar cambios](docs/repository-maintenance.md)

## Estado y próximos pasos

- **Implementado**. HU001 con CP001–CP004, prueba Java, tres Skills, workflow parametrizado e informe por correo. El responsable del proyecto confirmó el envío manual.
- **Por verificar en cada instalación**. Permisos, reglas de protección, secretos y evidencia del primer run programado. La configuración del repositorio de origen no se transfiere con el clon.
- **Mejoras posibles**. Fijar Maven con un wrapper, incorporar otros servicios cuando tengan criterios definidos y automatizar la revisión de enlaces.

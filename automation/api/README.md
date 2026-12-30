# Pruebas de servicios REST

[Inicio](../../README.md) · [Instalación paso a paso](../../docs/getting-started.md) · [Ambientes](../../docs/environments.md) · [Ejecución y evidencia](../../docs/test-execution.md)

## Instalación

Instalar JDK 17 y Maven 3.9 o superior. Comprobar con `java -version` y
`mvn -version` que Maven usa el JDK previsto. Desde automation/api ejecutar
`mvn test-compile` con acceso a Maven Central. La primera ejecución también descarga el proveedor de Surefire.

[Karate 1.5](https://github.com/karatelabs/karate/releases/tag/v1.5.0) requiere Java 17.
[karate-junit5 1.5.1](https://central.sonatype.com/artifact/io.karatelabs/karate-junit5/1.5.1)
aporta Jupiter API y Engine 5.10.2 mediante su POM. Surefire 3.5.2 detecta ApiTest.
El uso de call, match, tags y karate-config.js pertenece a Karate. El SOM, los paquetes,
los nombres de ambientes y un runner único son decisiones de este repositorio.

## Ejecución

Cada comando clean reemplaza los reportes anteriores. Ejecutar únicamente el alcance autorizado.

```sh
mvn clean test -Dkarate.options="--tags @local"
mvn clean test
mvn clean test -Dkarate.env=dev
mvn clean test -Dkarate.env=qa
mvn clean test -Dkarate.env=prd
mvn clean test -Dkarate.env=dev -Dkarate.options="--tags @smoke"
mvn clean test -Dkarate.env=qa -Dkarate.options="--tags @regression"
mvn clean test -Dkarate.env=qa -Dkarate.options="--tags @negative"
mvn clean test -Dkarate.env=prd -Dkarate.options="--tags @smoke"
mvn clean test -Dkarate.options="--tags @smoke"
mvn clean test -Dkarate.options="--tags @regression"
mvn clean test -Dkarate.options="--tags @negative"
mvn clean test -Dkarate.options="--tags @get-user --tags @CP002"
```

La suite completa incluye Java y cuatro CP con cinco GET. Smoke selecciona CP001.
Regression incluye los cuatro CP. Usar un hilo en JSONPlaceholder. Para un entorno propio
autorizado con datos equivalentes se puede añadir `-Dthreads=2`.

## Ambientes

karate-config.js normaliza karate.env a minúsculas y usa QA en ausencia de selección.
DEV_BASE_URL, QA_BASE_URL y PRD_BASE_URL prevalecen sobre config/dev.json,
config/qa.json y config/prd.json respectivamente. Los tres parten de JSONPlaceholder.
demo.json se conserva como archivo histórico y demo ya no es seleccionable.
Usar URL sin credenciales, consulta ni fragmento. Los redireccionamientos están desactivados.
La conexión tiene 5 s de límite y la lectura 10 s. PRD admite solo la URL exacta de
demostración y ejecución manual. Consultar la [política de CI](../../.github/skills/cicd-integration/references/operations.md).

Sin filtro se ejecuta all, incluida @local. Los tags seleccionan escenarios en el mismo runner.
Un tag inexistente falla por falta de escenarios. Desde la raíz, con Python 3.10+,
Java 17 y Maven, comprobar los argumentos y el contrato HTTP simulado localmente.

```sh
python3 -m unittest discover -s automation/ci -v
python3 automation/ci/check_local.py
```

La segunda prueba usa un puerto efímero de loopback y reemplaza target/ en cada ejecución.
Maven requiere dependencias disponibles en caché o acceso a Central.

## Evidencia y diagnóstico

- Abrir target/karate-reports/karate-summary.html junto con sus recursos.
  Los XML de ese directorio cuentan escenarios. target/surefire-reports/ registra el método JUnit que agrupa la suite.
- Ante cero escenarios comprobar tags y classpath. Un filtro vacío, una configuración inválida o un escenario fallido producen salida no cero.
- Ante errores de descarga comprobar DNS y acceso a Central. Ante timeout revisar disponibilidad y URL. Si falla match, comparar el XML y la respuesta con el CP antes de cambiar código.
- Si falla Java.type comprobar paquete, visibilidad y compilación con JDK 17.

## Extensión

Seguir la [arquitectura](../../.github/skills/karate-automation/references/architecture.md).
Buscar primero el verbo y la ruta en services/. Crear solo operaciones nuevas,
invocarlas con call desde features/ y validar allí. Separar entradas en test-data/,
cuerpos en payloads/ y patrones de Karate en schemas/. Agregar tags, actualizar
la matriz y ejecutar el filtro correspondiente. Mantener servicios fuera de features/.

Para añadir utilidades, seguir la [guía Java](../../.github/skills/karate-automation/references/java-integration.md)
y probar con @local antes de usarlas en CP. Los paquetes y carpetas de extensión se crean bajo demanda.

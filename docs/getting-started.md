# Instalación y primera ejecución

[Volver al README](../README.md)

**Objetivo.** Pasar de una carpeta vacía al primer reporte y comprobar por separado el entorno Java, el acceso a la API y el agente.

## 1. Preparar herramientas

Instala [Git](https://git-scm.com/downloads), un [JDK 17](https://adoptium.net/) y [Apache Maven](https://maven.apache.org/install.html) en el PATH. Se recomienda Maven 3.9 o posterior de la serie 3. Para los scripts instala [Python 3](https://www.python.org/downloads/) (se recomienda 3.10 o posterior). Usan la biblioteca estándar. El proyecto no requiere Python para ejecutar Maven.

Los comandos Maven sirven en macOS, Linux y PowerShell con las propiedades completas entre comillas. El entorno local comprobado es macOS. CI usa Ubuntu. En Windows se recomienda WSL para los scripts que invocan `mvn` como ejecutable.

```sh
git --version
java -version
javac -version
mvn -version
```

Verifica que Maven muestre Java 17. Si difiere de `java -version`, ajusta `JAVA_HOME` al directorio del JDK y revisa el PATH en una terminal nueva.

## 2. Obtener el proyecto

```sh
git clone --branch feature/develop https://github.com/eberssgarcia/ia-agent-automation-services.git
cd ia-agent-automation-services
git branch --show-current
git status -sb
```

Si ya clonaste la rama predeterminada, guarda tus cambios, ejecuta `git fetch origin` y `git switch feature/develop`. Comprueba que exista [automation/api/pom.xml](../automation/api/pom.xml). La rama `main` aloja el disparador programado y puede carecer del framework completo.

## 3. Abrir y reconocer el agente

1. Para trabajar con IA, abre la raíz con **File → Open Folder** en [VS Code](https://code.visualstudio.com/) o con `code .` si instalaste su CLI. Usa Copilot con acceso a agentes o un entorno compatible. Revisa los permisos antes de confiar en el proyecto.
2. Busca [quality-engineer.agent.md](../.github/agents/quality-engineer.agent.md) y las [tres Skills](../.github/skills/README.md). En el selector de agentes del chat busca **Services Quality Engineer Agent**.
3. Prueba una consulta de lectura como «Compara HU001 con CP003. Identifica el criterio y la expectativa sin editar archivos ni invocar HTTP». Debe citar AC003 y HTTP 404. Si el agente no aparece, revisa la carpeta abierta, el acceso a Copilot y la [guía de agentes](../.github/agents/README.md). Puedes continuar con Maven por separado.

## 4. Compilar y aislar la primera prueba

Desde la raíz ejecuta estos comandos. Permite acceso a Maven Central la primera vez, incluso con `@local`.

```sh
mvn -f automation/api/pom.xml test-compile
mvn -f automation/api/pom.xml clean test "-Dkarate.options=--tags @local"
```

Espera un escenario de interoperabilidad con Java. Si falla antes del runner, revisa el JDK, la conexión a Central y la configuración del proxy de Maven.

## 5. Ejecutar QA y abrir la evidencia

Verifica el [destino](environments.md) antes de usar la red. QA toma el JSON del proyecto si `QA_BASE_URL` está vacía. Ejecuta desde la raíz.

```sh
mvn -f automation/api/pom.xml clean test "-Dkarate.env=qa"
```

| Sistema | Abrir el reporte desde la raíz |
|---|---|
| macOS | `open automation/api/target/karate-reports/karate-summary.html` |
| Linux con escritorio | `xdg-open automation/api/target/karate-reports/karate-summary.html` |
| Windows PowerShell | `Start-Process .\automation\api\target\karate-reports\karate-summary.html` |

También puedes abrir el archivo con el navegador. Conserva los recursos contiguos. Comprueba el total de cinco escenarios para esta versión, la columna de fallos y el código de Maven. Si aparece un único test en Surefire, consulta la [lectura de resultados](test-execution.md).

## 6. Verificar las utilidades opcionales

Desde la raíz, usa `python3 --version` y `python3 -m unittest discover -s automation/ci -v`. En Windows puedes sustituir `python3` por `py -3`. Las pruebas sustituyen el cliente SMTP y no necesitan una cuenta de correo. Para errores de instalación consulta [diagnóstico](troubleshooting.md).

# Configurar Daily API tests en GitHub Actions

[Volver al README](../README.md)

**Objetivo.** Ejecutar una suite manualmente, configurar la ejecución cada cinco minutos y localizar su evidencia. Necesitas una cuenta con permiso de escritura para lanzar el workflow y permisos de administración para configurar el repositorio. En una copia propia sustituye los enlaces por los de tu repositorio.

## 1. Identificar el workflow y la revisión

1. Abre el [repositorio de referencia](https://github.com/eberssgarcia/ia-agent-automation-services). En **Code** comprueba que `feature/develop` contiene `automation/api` y `automation/ci`. La rama predeterminada es `main`.
2. Abre [.github/workflows/daily-api-tests.yml](../.github/workflows/daily-api-tests.yml). Un workflow describe eventos y trabajos que GitHub ejecuta en máquinas temporales. Aquí usa Ubuntu, Java 17 y Python. El job `tests` tiene un límite de 15 minutos.
3. Comprueba que Actions esté habilitado y permita las acciones de checkout, configuración de Java y publicación de artifacts. Para modificar el workflow usa una rama y un Pull Request (PR), es decir, una propuesta revisable antes de integrar cambios.
4. Distingue la **rama que proporciona el YAML** del **código probado**. En el evento programado y al seleccionar manualmente `main`, `TEST_REF` apunta a `feature/develop`. En otra rama manual se usa el SHA del evento. El job `parameters` obtiene el commit y valida la selección. `tests` descarga ese mismo SHA y vuelve a comprobar los parámetros antes de Maven.

Desde un clon puedes comparar las definiciones sin ejecutar la suite.

```sh
git fetch origin
git diff origin/main origin/feature/develop -- .github/workflows/daily-api-tests.yml
```

Un diff vacío indica que los dos YAML coinciden. Al revisar el run usa el campo **Commit SHA** del informe para identificar el código realmente probado.

## 2. Crear los ambientes

1. En **Settings → Environments** selecciona **New environment**. Crea `DEV`, `QA` y `PRD` individualmente y revisa la configuración de cada uno.
2. El job `tests` referencia el ambiente validado. Para PRD configura **Required reviewers** si tu plan y permisos lo permiten. Selecciona revisores, impide la autoaprobación si está disponible y guarda los cambios. Limita las ramas de despliegue a referencias aprobadas. Comprueba tanto la rama del evento como el código que se descarga.
3. Revisa quién puede cambiar `feature/develop`, los scripts y el workflow. Ese código puede intervenir en el envío de correo. En un repositorio compartido limita los secretos al ámbito necesario y protege las ramas. El YAML por sí solo no confirma que existan aprobaciones.

PRD solo admite ejecución manual sobre la URL exacta de JSONPlaceholder. Ninguna suite está autorizada para producción real. Véase [política de destinos](environments.md).

## 3. Crear o cambiar Variables

Las Variables guardan configuración visible. Reserva los Secrets para credenciales y direcciones privadas.

1. Entra al repositorio y abre **Settings**.
2. En la barra lateral elige **Secrets and variables → Actions**.
3. Abre la pestaña [Variables](https://github.com/eberssgarcia/ia-agent-automation-services/settings/variables/actions).
4. En **Repository variables** pulsa **New repository variable**.
5. Escribe el identificador exacto en **Name** y el contenido sin comillas en **Value**.
6. Pulsa **Add variable**. Repite por cada valor. Para cambiarlo abre el lápiz de la fila y guarda el valor actualizado antes de iniciar otro run.

| Name | Ejemplo | Uso y comportamiento si falta o está vacía |
|---|---|---|
| `DEFAULT_ENVIRONMENT` | `QA` | `pipeline.resolve` usa QA en el cron. Solo admite DEV o QA para este evento. |
| `DEFAULT_TEST_SUITE` | `all` | `pipeline.resolve` usa all en el cron. También acepta smoke, regression o negative. |
| `DEV_BASE_URL` | `https://jsonplaceholder.typicode.com` | Pruebas e informe DEV usan `config/dev.json` en su ausencia. |
| `QA_BASE_URL` | `https://jsonplaceholder.typicode.com` | Pruebas e informe QA usan `config/qa.json` en su ausencia. |
| `PRD_BASE_URL` | `https://jsonplaceholder.typicode.com` | PRD usa `config/prd.json` y comprueba que sea la demostración. |
| `EMAIL_ENABLED` | `true` | Habilita **Notify by email** en ejecuciones manuales. Si se omite, solo se intenta en las programadas. |

Los valores `DEFAULT_*` se necesitan antes de entrar al Environment. Defínelos en el repositorio. Para URLs se puede utilizar el Environment correspondiente. Evita duplicar nombres en varios ámbitos. Cambiar las variables del cron no altera las opciones predeterminadas del formulario manual.

## 4. Registrar Secrets de correo

1. En el repositorio abre **Settings → Secrets and variables → Actions**.
2. Elige la pestaña [Secrets](https://github.com/eberssgarcia/ia-agent-automation-services/settings/secrets/actions).
3. En **Repository secrets**, pulsa **New repository secret**.
4. En **Name** escribe uno de estos nombres exactos. En **Secret** pega únicamente su valor. Selecciona **Add secret**.
5. Repite para `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM` y `SMTP_TO`. La [guía de Gmail](gmail-smtp-setup.md) explica cómo obtenerlos y rotarlos.
6. Comprueba los nombres en la lista sin imprimir valores. Si optas por secretos de Environment, configura los que necesite cada ambiente autorizado en **Settings → Environments**.

El paso de envío necesita los secretos cuando hay informe y la condición de notificación se cumple. Un cron sin credenciales puede terminar con error aunque Maven pase.

## 5. Lanzar una prueba manual

1. En el repositorio selecciona **Actions**.
2. En la lista de workflows abre [Daily API tests](https://github.com/eberssgarcia/ia-agent-automation-services/actions/workflows/daily-api-tests.yml).
3. Pulsa **Run workflow** para abrir el formulario.
4. En **Branch** elige `feature/develop` para utilizar su definición y código.
5. En **Select execution environment** (`environment`) elige DEV, QA (inicial) o PRD de demostración.
6. En **Select test suite** (`test_suite`) elige una fila de la tabla. Por defecto aparece `all`. Para una primera comprobación breve usa QA y smoke.
7. Comprueba si el correo manual está habilitado. Lanza solo envíos autorizados. Pulsa **Run workflow** para confirmar.
8. Abre la nueva ejecución. Revisa **parameters** y después **tests**. Si está esperando autorización, comprueba el Environment antes de aprobar.
9. Examina **Run Karate**, **Build sanitized reports**, la carga del archivo y **Notify by email**. Un paso omitido no acredita un envío.
10. Vuelve a **Summary**, descarga el artifact y comprueba los datos del informe.

[Pipeline.py](../automation/ci/pipeline.py) construye argumentos separados para `mvn clean test "-Dkarate.env=qa"` desde `automation/api/`, normalizando el ambiente. El argumento adicional depende de la suite.

| Suite | Argumento Maven adicional | Cobertura del ejemplo |
|---|---|---|
| `all` | Ninguno | Cuatro CP y Java |
| `smoke` | `"-Dkarate.options=--tags @smoke"` | CP001 |
| `regression` | `"-Dkarate.options=--tags @regression"` | CP001–CP004 |
| `negative` | `"-Dkarate.options=--tags @negative"` | CP003 |

Un parámetro inválido bloquea la ejecución. Las pruebas mantienen el código de salida de Maven. Los [comandos locales](test-execution.md) permiten reproducir la selección.

## 6. Interpretar la frecuencia de ejecución

El evento `schedule` lee el YAML de la rama predeterminada y no recibe los inputs del formulario. El cron tiene cinco campos en orden de minuto, hora, día del mes, mes y día de la semana. Los asteriscos indican todos los valores del campo.

El cron vigente `2-57/5 * * * *` solicita una ejecución cada cinco minutos (02, 07, 12 y así hasta 57 de cada hora). Esto equivale a 288 turnos al día, con un intento de correo por cada ejecución programada que genere informe. Revisa los límites del proveedor SMTP, el almacenamiento de artifacts y el volumen de solicitudes al destino. Cambiar `EMAIL_ENABLED` solo afecta los envíos manuales.

Para comprobar el disparador, abre **Actions → Daily API tests**, filtra por evento `schedule` y revisa la rama `main`. El SHA del código probado se encuentra en el informe. Una ejecución manual solo comprueba el camino `workflow_dispatch`.

Sin variables, se ejecuta QA con `all`. Con `DEFAULT_ENVIRONMENT=DEV` y `DEFAULT_TEST_SUITE=negative` se selecciona CP003 en DEV. Si se configura PRD se rechaza la ejecución. GitHub puede retrasar u omitir turnos por carga. Un cambio de horario requiere revisar y actualizar el YAML de `main`. Cambiar solo la rama probada no modifica el disparador.

## 7. Descargar y validar la evidencia

Un artifact conserva archivos del runner al terminar el job. Tras Maven, [generate_report.py](../automation/ci/generate_report.py) lee XML y duración. Si el paso de informes termina correctamente, `actions/upload-artifact@v4` publica `automation/api/target/quality-report/` con retención configurada de **14 días**.

1. Abre **Actions → Daily API tests → ejecución → Summary → Artifacts** con sesión iniciada.
2. Descarga el ZIP. Un nombre como `karate-report-qa-smoke-123-1` identifica ambiente, suite, ID e intento.
3. Extrae los archivos y abre `index.html`. Verifica ambiente, suite, origen de URL, evento, SHA, métricas y enlace al run. `email.html` y `subject.txt` permiten revisar la notificación.
4. El informe nativo con detalle HTTP queda fuera del ZIP. Para inspeccionarlo reproduce la suite localmente y abre `automation/api/target/karate-reports/karate-summary.html`. Protege las trazas antes de compartirlas.

## 8. Resolver incidentes

Si falta el workflow o el cron, comprueba la rama predeterminada y que Actions esté habilitado. Ante variables o secretos ausentes revisa nombre, ámbito y evento. Si falla Maven, hay cero escenarios, falta el reporte o no llega el correo, busca el **primer paso fallido** en la [guía de diagnóstico](troubleshooting.md).

Documentación oficial de GitHub sobre [ejecución manual](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow), [schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule), [variables](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables), [secretos](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets), [ambientes](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) y [artifacts](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).

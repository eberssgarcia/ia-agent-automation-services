# Operación de pruebas continuas

## Parameterized Pipelines y GitHub Actions Inputs

En Actions → Daily API tests → Run workflow elegir una rama aprobada, environment
(DEV, QA, PRD) y test_suite (smoke, regression, negative, all). Por ejemplo,
DEV + smoke ejecuta CP001. El job parameters valida ambos antes de habilitar tests.
Cada valor entra por una variable de entorno. El segundo job vuelve a comprobar
que el destino coincide con el aprobado.

## Scheduled Execution Defaults

El cron `0 20 * * *` solicita una ejecución todos los días a las 15:00 de Perú.
GitHub puede retrasarla. Mantener el workflow en la rama predeterminada.
El evento schedule ignora los inputs. Sin variables se ejecuta QA + all.
Por ejemplo, DEFAULT_ENVIRONMENT=DEV y DEFAULT_TEST_SUITE=negative ejecutan
CP003 todos los días a las 15:00 de Perú. Un valor inválido o PRD detiene el primer job antes de Maven.

## Environment Management y GitHub Variables

En Settings → Secrets and variables → Actions → Variables definir los valores
programados a nivel de repositorio. En Settings → Environments crear DEV, QA y PRD
antes de habilitar el workflow. Definir la URL en el Environment correspondiente.

| Variable | Ámbito | Ausencia o valor vacío |
|---|---|---|
| DEFAULT_ENVIRONMENT | Repositorio | QA |
| DEFAULT_TEST_SUITE | Repositorio | all |
| DEV_BASE_URL | DEV | config/dev.json |
| QA_BASE_URL | QA | config/qa.json |
| PRD_BASE_URL | PRD | config/prd.json |

Los tres JSON apuntan inicialmente a https://jsonplaceholder.typicode.com.
Las URLs son configuración pública sin credenciales. Reservar DEV y QA para
destinos de prueba autorizados. No asignarles direcciones de producción.

## Tag-Based Execution y Dynamic Maven Arguments

pipeline.py construye una lista de argumentos para subprocess.run. Normaliza
karate.env a minúsculas y añade un único argumento karate.options con --tags
y @smoke, @regression o @negative. all omite el filtro. Los servicios @ignore
quedan fuera del descubrimiento. Consultar los [comandos](../../../../automation/api/README.md).
El runner falla sin escenarios y el proceso conserva la salida de Maven.

## GitHub Environments y Production Safety

En PRD limitar ramas de despliegue a la rama protegida, configurar Required reviewers,
impedir autoaprobación y desactivar omisión administrativa cuando el plan lo permita.
Revisar cambios de workflow, scripts, features y URL antes de aprobar. Si faltan
protecciones mantener el bloqueo de destinos reales. Estas reglas se administran
en GitHub y no se instalan al copiar el YAML.

PRD manual admite las cuatro suites solo para la URL exacta de JSONPlaceholder.
No hay CP autorizados para producción real. El bloqueo en karate-config.js se
aplica también a Maven local. Antes de habilitar un destino real se requerirá
una lista explícita y revisada de CP, métodos de lectura, rutas y destinos,
sin redirecciones y con aprobación. @smoke por sí solo no autoriza operaciones.
Excluir escrituras, pruebas destructivas, carga y seguridad. Una URL bajo DEV
o QA debe verificarse administrativamente porque el nombre no acredita su naturaleza.

## Evidencia y notificación

Tras Maven se leen los XML de Karate, sin sumar otra vez el runner Surefire.
La tasa es aprobados sobre total, incluidos omitidos reportados por XML.
Los filtrados quedan fuera del total. La duración corresponde a elapsedTime
de Karate. Si falta evidencia se informa FAILED con tasa o tiempo N/A según proceda.
Solo se publica target/quality-report/ con resumen, HTML de correo y asunto.
El artefacto karate-report-qa-regression-123-1 identifica ambiente, suite, run e intento.
Las trazas HTTP originales quedan fuera del artefacto. Revisar también los logs
del runner antes de introducir datos privados.

El envío es obligatorio en ejecuciones programadas, incluso con fallos de Maven si hay informe. Configurar como Secrets
SMTP_HOST, SMTP_PORT (587 por defecto), SMTP_USER, SMTP_PASSWORD, SMTP_FROM y SMTP_TO
en el repositorio o en el Environment autorizado. Usar un servidor con STARTTLS. Para notificaciones manuales activar EMAIL_ENABLED=true como
variable del repositorio solo cuando todos los ambientes tengan configuración.
El asunto incluye estado, ambiente y suite. La prueba unitaria sustituye SMTP
por un doble local. Nunca usar credenciales reales en pruebas locales.

El workflow en main ejecuta todos los días a las 15:00 de Perú el código de feature/develop. Los dos jobs usan la misma revisión. Configurar SMTP_TO en Secrets con el destinatario de cada informe.

[Configuración de Actions](../../../../docs/github-actions-setup.md) · [Correo y rotación](../../../../docs/gmail-smtp-setup.md)

# Diagnóstico por etapa

[Volver al README](../README.md)

**Objetivo.** Encontrar el primer fallo observable y comprobar la corrección sin ocultar defectos. Necesitas la revisión probada, el ambiente y la suite. En GitHub abre el run y revisa el primer paso rojo.

## 1. Aislar la causa

Desde la raíz, empieza por la comprobación que corresponda. Guarda antes cualquier evidencia de `target/` que necesites conservar.

```sh
git status -sb
git rev-parse HEAD
java -version
mvn -version
python3 -m unittest discover -s automation/ci -v
mvn -f automation/api/pom.xml clean test "-Dkarate.options=--tags @local"
```

Las pruebas de Python simulan SMTP. La prueba Java no invoca JSONPlaceholder. Si ambas pasan pero falla el caso funcional, compara el destino, los datos y el contrato del caso.

## 2. Revisar el síntoma

| Síntoma | Qué comprobar y cómo validar |
|---|---|
| Falta el POM o el agente | Confirma `feature/develop` y la raíz abierta. Comprueba que existe `automation/api/pom.xml`. Revisa el acceso del cliente a agentes. |
| Maven no compila o no descarga | Comprueba JDK 17 en `mvn -version`, resolución DNS, proxy y acceso a Central. Prueba `mvn -f automation/api/pom.xml test-compile`. |
| El workflow no aparece o falta Run workflow | En `main` debe existir la ruta YAML con `workflow_dispatch`. Revisa permisos de escritura y políticas de Actions. |
| No aparece el cron | Comprueba `schedule` en la rama predeterminada y el historial del evento, no solo los runs manuales. Revisa UTC, posibles demoras y si el workflow está deshabilitado. |
| Falta una variable o se usa QA inesperadamente | Revisa **Variables**, ámbito y nombre exacto. En una ejecución manual mandan los inputs. En el cron, valores vacíos activan los predeterminados. Un Environment puede estar esperando aprobación. |
| PRD bloqueado | Revisa evento y URL exacta. Reproduce solo con la demostración manual. Mantén el bloqueo para destinos reales. |
| Cero escenarios | Usa `all` sin filtro, comprueba tags y ruta `features/`. Una sola prueba Surefire puede agrupar varios escenarios. |
| Falla una expectativa | Identifica el CP en el HTML, revisa estado y cuerpo contra el requerimiento. Por ejemplo, 404 es correcto para CP003. No cambies la aserción para ocultar diferencias. |
| No hay XML o HTML | Verifica que Maven alcanzó el runner y que otro `clean` no reemplazó la salida. Si faltan XML, el informe consolidado puede indicar cero casos y FAILED. |
| No hay artifact | Revisa el paso de informes y el de carga. Si Maven se omitió o falló la generación, puede faltar el ZIP. Comprueba la retención de 14 días. |
| Falta un Secret | Verifica el nombre y el Environment del job. Corrige en Secrets y crea una ejecución nueva. No vuelques variables en logs. |
| No llega el correo | Distingue un paso omitido de un error SMTP. Revisa `EMAIL_ENABLED` en manual, STARTTLS 587, credencial de aplicación y Spam. Sigue la [guía Gmail](gmail-smtp-setup.md). |

## 3. Confirmar y registrar

1. Repite únicamente el alcance autorizado en la misma revisión o registra el SHA corregido.
2. Comprueba que el total sea el previsto y el código de salida coincida con los resultados. Para QA smoke se espera CP001.
3. Conserva ID de ejecución, paso, síntoma y resultado saneado. Evita adjuntar trazas HTTP completas, credenciales o direcciones privadas.

Consulta [eventos de GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) y [configuración de Maven](https://maven.apache.org/settings.html).

# Ejecución y lectura de resultados

[Volver al README](../README.md)

**Objetivo.** Seleccionar la cobertura necesaria y comprobar lo ejecutado. Requiere [Java y Maven](getting-started.md) y un [destino autorizado](environments.md) para las pruebas HTTP.

## 1. Elegir una ejecución

Abre una terminal en la raíz y entra en el módulo.

```sh
cd automation/api
```

Selecciona una fila. Cada ejecución limpia `target/`. Guarda la evidencia anterior que necesites antes de continuar. Las cantidades corresponden a la suite de HU001 actual.

| Alcance | Comando desde `automation/api/` | Resultado esperado |
|---|---|---|
| All | `mvn clean test` | QA, 4 CP y 1 local, 5 GET |
| Smoke | `mvn clean test "-Dkarate.env=dev" "-Dkarate.options=--tags @smoke"` | CP001, 1 GET |
| Regression | `mvn clean test "-Dkarate.env=qa" "-Dkarate.options=--tags @regression"` | CP001 a CP004, 5 GET |
| Negative | `mvn clean test "-Dkarate.env=qa" "-Dkarate.options=--tags @negative"` | CP003, 1 GET |
| PRD de demostración | `mvn clean test "-Dkarate.env=prd" "-Dkarate.options=--tags @smoke"` | CP001, 1 GET |
| Solo Java | `mvn clean test "-Dkarate.options=--tags @local"` | 1 escenario sin llamadas HTTP a la API |

`all` significa omitir el filtro. El tag `@all` no existe. Para combinar operación y CP usa dos condiciones. Puedes añadir `-Dkarate.env=qa` a cualquier comando sin ambiente.

```sh
mvn clean test "-Dkarate.env=qa" "-Dkarate.options=--tags @get-user --tags @CP002"
```

Se espera HTTP 200 y los campos del contrato. En CP003, recibir HTTP 404 es un éxito. El runner usa un hilo por defecto. Reserva el paralelismo para servicios propios autorizados.

## 2. Interpretar el resultado

1. Revisa el código de salida inmediatamente con `echo $?` en Bash o `$LASTEXITCODE` en PowerShell. Un código distinto de cero requiere diagnóstico.
2. Abre `target/karate-reports/karate-summary.html` y entra en la feature. Correlaciona título y tag con la [matriz](../output/test-cases/get-user-automation.md).
3. Usa `target/karate-reports/features.users.get-user.xml` para los CP y `features.java-interop.xml` para Java cuando estén seleccionados. Los XML de `target/surefire-reports/` cuentan el método contenedor. Sumarlos duplicaría evidencia.
4. Si no hay escenarios comprueba los tags y `classpath:features`. Un filtro sin coincidencias hace fallar el runner. Ante una aserción fallida compara el paso y el criterio antes de cambiar expectativas.

## 3. Comparar con CI

En [Daily API tests](github-actions-setup.md) elige el mismo ambiente y suite. Verifica el SHA del informe y la URL sin ruta antes de comparar. El resumen agregado usa los casos de los XML de Karate. La tasa es aprobados divididos por el total, incluidos los omitidos registrados. Los casos filtrados quedan fuera. La duración procede de `elapsedTime` en `karate-summary-json.txt`.

`PASSED` exige éxito de Maven, al menos un escenario aprobado y cero fallos. Sin casos se informa `FAILED` y una tasa `N/A`. Si falta el resumen se muestra `N/A` como duración. Un fallo posterior al generar el artifact o enviar correo puede dejar el job en rojo aunque las pruebas pasen.

Referencias de [Maven Surefire](https://maven.apache.org/surefire/maven-surefire-plugin/) y [Karate](https://github.com/karatelabs/karate/tree/v1.5.1).

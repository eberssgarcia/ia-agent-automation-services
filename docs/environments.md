# Ambientes y destinos autorizados

[Volver al README](../README.md)

**Objetivo.** Comprobar adónde se enviará cada solicitud. Requiere acceso a la configuración de la suite y autorización sobre el destino.

## 1. Resolver el destino

1. Elige `-Dkarate.env=dev`, `qa` o `prd`. Sin selección, [karate-config.js](../automation/api/src/test/resources/karate-config.js) usa QA. Normaliza mayúsculas y rechaza otros nombres antes de cargar el archivo. `demo.json` es histórico.
2. Identifica el JSON correspondiente en `automation/api/src/test/resources/config/`. El archivo debe existir aunque se suministre una variable.
3. Si la variable del proceso tiene un valor no vacío, sustituye `baseUrl`. De lo contrario se conserva el valor del JSON. No hay lectura automática de archivos `.env`.

| Ambiente | Archivo | Variable | Uso inicial |
|---|---|---|---|
| DEV | [dev.json](../automation/api/src/test/resources/config/dev.json) | `DEV_BASE_URL` | Desarrollo |
| QA | [qa.json](../automation/api/src/test/resources/config/qa.json) | `QA_BASE_URL` | Predeterminado |
| PRD | [prd.json](../automation/api/src/test/resources/config/prd.json) | `PRD_BASE_URL` | Solo demostración manual |

Los tres archivos son independientes y parten de `https://jsonplaceholder.typicode.com`. La cabecera común pide JSON. Los límites son 5 s para conectar y 10 s para leer. No se siguen redirecciones.

## 2. Probar una sobrescritura temporal

Ejecuta desde la raíz. Se utiliza el mismo destino de demostración para evitar llamadas a destinos desconocidos.

**macOS o Linux**

```sh
QA_BASE_URL=https://jsonplaceholder.typicode.com mvn -f automation/api/pom.xml clean test "-Dkarate.env=QA" "-Dkarate.options=--tags @smoke"
```

**PowerShell**

```powershell
$previousUrl = $env:QA_BASE_URL
try {
    $env:QA_BASE_URL = "https://jsonplaceholder.typicode.com"
    mvn -f automation/api/pom.xml clean test "-Dkarate.env=QA" "-Dkarate.options=--tags @smoke"
} finally {
    $env:QA_BASE_URL = $previousUrl
}
```

Comprueba que aparece CP001. Para verificar la precedencia contra un servicio local usa `python3 automation/ci/check_local.py` desde la raíz en macOS, Linux o WSL. Requiere Maven, dependencias y permiso para abrir un puerto de loopback. Sobrescribe `target/` en cada caso.

## 3. Configurar CI y proteger PRD

En [Variables de Actions](github-actions-setup.md) registra las URLs como configuración no sensible. El workflow pasa `vars` al proceso de pruebas. Los valores programados se resuelven antes de seleccionar el Environment del job. Mantén los valores predeterminados en el repositorio.

- Ante una URL inválida comprueba esquema, host y ruta. Evita usuario, contraseña, query y fragmento. Usa HTTPS en servicios externos.
- PRD exige la URL exacta de demostración, incluso sin barra final. Una programación en PRD se rechaza antes de Maven. No existe autorización para producción real. El tag `@smoke` por sí solo no garantiza seguridad.
- Verifica también DEV y QA. El código no puede identificar un endpoint real de producción oculto tras otra etiqueta. Limita cualquier ampliación futura a destinos, métodos, datos y CP aprobados. Revisa permisos y registros antes del despliegue.

## 4. Incorporar otro ambiente en una revisión futura

1. Acordar usos y permisos. Añadir un JSON del mismo formato y actualizar la lista permitida de `karate-config.js` y su [plantilla](../.github/skills/karate-automation/assets/karate-config-template.js).
2. Ajustar `validate` y la política de `resolve` en [pipeline.py](../automation/ci/pipeline.py), inputs y variable de URL en el workflow. Revisar los valores que toma el informe.
3. Crear el GitHub Environment y sus protecciones. Añadir pruebas de aceptación y rechazo a [test_pipeline.py](../automation/ci/test_pipeline.py) y la simulación local. Validar con `python3 -m unittest discover -s automation/ci -v` y revisar el cambio mediante PR.

Referencias oficiales de GitHub sobre [variables](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables) y [ambientes](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).

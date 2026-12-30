# Arquitectura de automatización REST

El objetivo es cambiar una operación HTTP en un solo lugar y conservar expectativas independientes por CP. Page Object Model agrupa selectores y acciones por página. En nuestra adaptación Service Object Model (SOM), el objeto es una operación sobre un recurso y su interfaz son los argumentos y resultados de una feature invocable.

```text
automation/api/
  pom.xml
  src/test/java/com/qea/
    runners/ApiTest.java
    utils/RandomUtils.java
    clients/ models/ validators/ constants/ extensions/
  src/test/resources/
    karate-config.js
    logback-test.xml
    config/{dev,qa,prd}.json
    features/<dominio>/
    services/<dominio>/
    test-data/<dominio>/
    schemas/<dominio>/
    payloads/
    common/{authentication,headers,functions}/
```

Crear directorios de extensión solo al usarlos. Maven copia resources al classpath.
El runner descubre únicamente features funcionales y técnicas bajo features/.
El servicio lleva @ignore para permitir llamadas sin entrar en el descubrimiento general.

```mermaid
flowchart LR
  Maven --> Surefire --> ApiTest --> Features
  Config --> Features
  Datos --> Features
  Features -->|call| Servicio --> API
  Servicio -->|resultado| Features
  Features --> Assertions --> Reportes
  Esquemas --> Assertions
```

El servicio recibe parámetros por nombre, configura path, param, header y request según el contrato y ejecuta method. Una llamada asignada conserva el contexto del escenario y expone response, responseStatus, responseHeaders y responseTime. No fijar status en el servicio.

```mermaid
sequenceDiagram
  participant CP as CP004
  participant S as get-user
  CP->>S: call con ids.existing
  S-->>CP: first
  CP->>CP: verificar 200
  CP->>S: call con ids.existing
  S-->>CP: second
  CP->>CP: verificar 200 y comparar cuerpos
```

CP003 reutiliza el mismo servicio con ids.missing y espera 404. Para escalar, agrupar operaciones por dominio y compartir payloads, autenticación, cabeceras o funciones solo cuando exista reutilización real. Extraer lógica común a common/ sin introducir dependencias entre escenarios. Ampliar filtros por tags antes de añadir runners.

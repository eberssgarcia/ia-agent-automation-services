# Interoperabilidad Java

Karate permite cargar clases públicas del classpath de pruebas con Java.type().
Compilar con Maven antes de invocarlas. En src/test/java/com/qea usar paquetes según la necesidad.

| Paquete | Uso |
|---|---|
| runners | Entrada JUnit y propagación de errores |
| utils | Funciones estáticas sin estado compartido |
| clients | SDK externos que requieran Java |
| models | DTO o POJO con constructor público y accesores para un SDK |
| validators | Reglas complejas reutilizadas con diagnóstico |
| constants | Constantes de dominio compartidas en Java |
| extensions | Adaptadores adicionales |

El ejemplo de utils usa un constructor privado y métodos públicos estáticos.
La prueba features/java-interop.feature permite comprobarlo sin red.

```gherkin
* def RandomUtils = Java.type('com.qea.utils.RandomUtils')
* def transactionId = RandomUtils.generateUUID()
* def email = RandomUtils.generateEmail()
* match transactionId == '#uuid'
* assert email.endsWith( '@example.invalid')
```

Para un POJO requerido por una biblioteca cargar su clase, instanciarla con new
y llamar sus setters. Para un validador puro devolver un resultado comprobable
desde la feature. Mantener la decisión de éxito visible en el escenario.
Preferir JSON, match y funciones Karate para contratos simples. Evitar envolver
HTTP en Java o generar identificadores aleatorios para búsquedas con datos conocidos.

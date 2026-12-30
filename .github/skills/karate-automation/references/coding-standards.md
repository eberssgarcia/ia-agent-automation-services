# Estándares de implementación

- Aplicar KISS y YAGNI. Mantener una sola responsabilidad por componente. Aplicar DRY a operaciones y configuración conservando la intención de cada prueba.
- Usar kebab-case para archivos feature, camelCase para variables Karate y métodos Java, PascalCase para clases y paquetes en minúsculas. En Java aplicar SOLID, limitar visibilidad y evitar estado global mutable.
- Escribir Scenario con el comportamiento observable. Reservar Background para preparación común independiente. Usar Given para datos, When para acción y Then para expectativas. Usar Scenario Outline y Examples para variaciones equivalentes con identificación inequívoca por fila.
- Separar cuerpos en payloads/, entradas JSON o CSV en test-data/ y patrones Karate en schemas/. Estos patrones usan marcadores como #string y no implementan JSON Schema. Usar datos fijos cuando determinan el resultado.
- Validar estado antes del cuerpo. Usar contains para campos requeridos si se admiten adicionales, igualdad completa cuando el CP la exige y predicados para restricciones documentadas. Evitar comprobaciones de mera presencia si el tipo es conocido.
- Centralizar URL, timeouts y cabeceras en karate-config.js y config/. Leer secretos desde el entorno. Evitar credenciales en URLs, fixtures, trazas e informes. Revisar y sanear evidencias antes de compartir.
- Fallar temprano ante configuración inválida. Prohibir esperas arbitrarias, dependencia de orden, reintentos para ocultar fallos y relajación de expectativas. Registrar ambiente, comando, paso fallido y diferencia observada sin datos sensibles.

## Trazabilidad

Conservar @CP001 y combinarlo con @get-user y @HU001. Si se repite un ID, filtrar por operación y CP juntos. Asociar @AC001 solo cuando exista. Marcar el subconjunto crítico con @smoke, la suite funcional con @regression y errores previstos con @negative.

Mantener `output/test-cases/<operación>-automation.md` separado del diseño.
Registrar Requirement ID, Acceptance Criteria ID (o regla sin AC), Test Case ID,
Feature file, Scenario, Automation status, Execution status y Observations.
Distinguir automatizado de pendiente y PASS de FAIL, bloqueado o sin ejecutar.
Indicar fecha, entorno, evidencia y motivo de cualquier brecha. Un filtro parcial no certifica la suite.

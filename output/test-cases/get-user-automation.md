# HU001 · Evidencia de automatización

[Requerimiento](../../input/requirements/get-user.md) · [CP originales](get-user-test-cases.md) · [Feature](../../automation/api/src/test/resources/features/users/get-user.feature)

Ejecución demo del 2026-12-30 con un hilo. Maven terminó con código 0.
Evidencia local en `automation/api/target/karate-reports/features.users.get-user.xml`.
Rutas relativas a src/test/resources. La prueba técnica @local queda fuera de HU001.

| Requirement ID | Acceptance Criteria ID | Test Case ID | Feature file | Scenario | Automation status | Execution status | Observations |
|---|---|---|---|---|---|---|---|
| HU001 | AC001 | CP001 | features/users/get-user.feature | Consultar usuario existente | Automatizado | PASS | ID 1, HTTP 200 |
| HU001 | AC002 | CP002 | features/users/get-user.feature | Validar campos obligatorios y tipos | Automatizado | PASS | HTTP 200, id entero y tres cadenas. Sin igualdad de valores exactos |
| HU001 | AC003 | CP003 | features/users/get-user.feature | Consultar usuario inexistente | Automatizado | PASS | ID 99999, HTTP 404 sin condición sobre el cuerpo |
| HU001 | Sin AC | CP004 | features/users/get-user.feature | Comparar dos consultas del mismo usuario | Automatizado | PASS | Regla de solo lectura. Dos HTTP 200 con cuerpos iguales. Sin visibilidad del estado persistido |

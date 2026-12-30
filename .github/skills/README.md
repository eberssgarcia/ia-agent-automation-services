# Agent Skills del proyecto

[Agent Skills](https://agentskills.io/specification) define un directorio con SKILL.md,
metadatos name y description e instrucciones. references/ y assets/ son opcionales.
La ubicación .github/skills y las rutas de entrada y salida corresponden a este proyecto.

## Progressive Disclosure

1. Los metadatos permiten identificar la capacidad relevante.
2. Al seleccionarla, leer el procedimiento de SKILL.md.
3. Consultar los recursos indicados para la tarea. En Karate leer primero las tres referencias y abrir solo las plantillas necesarias.

Las [referencias](karate-automation/references/) explican las decisiones.
Los [assets](karate-automation/assets/) sirven de punto de partida para crear archivos.
Mantener las plantillas de infraestructura alineadas con los archivos ejecutados al cambiar versiones.

## Skill Composition

[test-case-generator](test-case-generator/SKILL.md) transforma requerimientos en CP.
[karate-automation](karate-automation/SKILL.md) reutiliza los CP para producir escenarios y reportes.
El agente enlaza ambas etapas mediante los IDs del documento de diseño. Una matriz
de ejecución independiente evita que los resultados alteren el contrato original.

## Integración continua

[cicd-integration](cicd-integration/SKILL.md) consume el framework de karate-automation.
La parametrización separa la selección de ambiente y suite de la definición de pruebas.
La [guía operativa](cicd-integration/references/operations.md) explica los inputs,
valores programados, controles de producción y evidencias. El workflow y las plantillas
ejecutables son la fuente de referencia para mantener alineados CI y ejecución local.

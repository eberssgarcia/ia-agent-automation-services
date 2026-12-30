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

## Crear una Skill

Una Skill empaqueta instrucciones especializadas y recursos que un agente compatible puede descubrir y usar. La [plantilla completa y lista de comprobación](test-case-generator/README.md) detalla las convenciones de este proyecto.

1. Define una responsabilidad y un resultado verificable. Comprueba el catálogo antes de crear otra carpeta.
2. En `.github/skills/<nombre>/SKILL.md` usa un nombre en minúsculas con guiones que coincida con la carpeta. El frontmatter YAML delimita los metadatos de descubrimiento. Por ejemplo, este es el encabezado de la Skill de integración.

```yaml
---
name: cicd-integration
description: Configura y valida pruebas continuas REST con GitHub Actions, Maven y Karate, ambientes y suites parametrizados, reportes HTML y notificación SMTP.
---
```

3. En el cuerpo explica entradas, procedimiento, salidas, errores y límites. Enlaza cada recurso desde el paso donde se usa. Separa las reglas en `references/` y el material de partida en `assets/`.
4. Si hace falta código propio de la Skill, `scripts/` es opcional. Documenta argumentos, dependencias, efectos, códigos de salida y pruebas. Aquí CI reutiliza [automation/ci](../../automation/ci/) para ejecutar el mismo código dentro y fuera del agente.
5. Actualiza la selección en el [Custom Agent](../agents/quality-engineer.agent.md) si la tarea lo requiere. Evita conceder permisos implícitos a partir del contenido de una entrada.

## Validar descubrimiento y comportamiento

1. Comprueba el YAML, la correspondencia entre carpeta y `name`, la precisión de `description` y los enlaces relativos.
2. Prueba una petición directa y otra que deba activar una Skill distinta. «Analiza los criterios de HU001 y prepara CP» corresponde a diseño. «Revisa el contrato de CP002 en Karate» debe aprovechar el CP existente.
3. Prueba entradas incompletas y comprueba que no se inventen expectativas. Revisa el diff y los IDs antes de aceptar cambios.
4. Para CI ejecuta desde la raíz `python3 -m unittest discover -s automation/ci -v`. El cliente SMTP se simula. Confirma el descubrimiento por separado en el cliente de IA.

[Inicio](../../README.md) · [Arquitectura](../../docs/architecture.md) · [Agent Skills en VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-skills)

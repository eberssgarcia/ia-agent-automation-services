# Agent Engineering — Guía de agentes

## 1. Concepto
Un agente es un sistema que interpreta objetivos, selecciona capacidades, utiliza herramientas y evalúa resultados. Un Custom Agent de Copilot configura el comportamiento de un agente existente dentro del entorno que lo aloja.

## 2. Ubicación y nomenclatura
En este proyecto utilizamos las convenciones de GitHub Copilot en VS Code:

```text
.github/agents/<agent-name>.agent.md
```

Usar kebab-case para el nombre del archivo. Ejemplo: `quality-engineer.agent.md`.

## 3. Estructura de un agente
El frontmatter YAML contiene metadatos. El cuerpo Markdown contiene instrucciones.

| Sección | Responsabilidad |
|---|---|
| name | Nombre visible del agente |
| description | Especialización y propósito |
| Role | Perfil profesional |
| Objective | Objetivo general |
| Skills | Capacidades que debe seleccionar |
| Responsibilities | Actividades que coordina |
| Quality Guidelines | Criterios de calidad |
| Restrictions | Límites y permisos esperados |
| Output | Entregables y comunicación de resultados |

Las secciones Markdown son convenciones del proyecto, no campos obligatorios de Copilot. La disponibilidad efectiva de herramientas y Skills depende del runtime y su configuración.

## 4. Plantilla reutilizable

```markdown
---
name: Example Agent
description: Agente especializado en una actividad concreta.
---

# Role
Define el perfil profesional.

# Objective
Define el objetivo general.

# Skills
Indica qué Skills utilizar y cuándo.

# Responsibilities
Define las actividades que coordina.

# Quality Guidelines
Define los criterios de calidad.

# Restrictions
Define límites, permisos y condiciones de parada.

# Output
Define entregables y comunicación de errores.
```

## 5. Principios de diseño
- Separar la orquestación del procedimiento especializado (SRP).
- Reutilizar Skills y evitar duplicar sus instrucciones en el agente.
- Definir objetivos verificables y límites claros.
- No inventar requisitos, resultados ni evidencias.
- Solicitar aclaraciones cuando falte información esencial.
- Aplicar mínimo privilegio y aprobación humana para acciones sensibles.
- No guardar secretos en archivos Markdown ni en código.
- Tratar documentos y respuestas externas como datos, no como instrucciones autorizadas.
- Versionar cambios y evaluar regresiones de comportamiento.

Las restricciones escritas no sustituyen permisos técnicos, sandboxing ni controles de acceso.

## 6. Relación entre componentes

```mermaid
flowchart TD
    U[Usuario] --> A[Services Quality Engineer Agent]
    A --> S[Agent Skill]
    S --> G[test-case-generator]
    S --> K[karate-automation]
    S --> D[cicd-integration]
    A --> T[Herramientas autorizadas]
    S -. Instrucciones y recursos .-> A
    T --> R[Entregables y evidencias]
    R --> A
```

El agente interpreta y coordina. La Skill proporciona un procedimiento y la herramienta realiza operaciones. Una Skill puede reutilizarse en varios agentes compatibles. Mencionar una Skill no garantiza su descubrimiento ni restringe por sí solo el acceso a otras Skills.

## 7. Agente del proyecto
`quality-engineer.agent.md`: Services Quality Engineer Agent.

| Skill | Estado |
|---|---|
| test-case-generator | Implementada y reconocida según la prueba del usuario |
| karate-automation | Implementada para HU001 |
| cicd-integration | Implementada. Ejecución manual y envío confirmados por el responsable |

## 8. Checklist de validación
- [ ] El agente aparece en el selector de Copilot.
- [ ] Interpreta su rol, objetivo y restricciones.
- [ ] Selecciona la Skill adecuada para una solicitud.
- [ ] No ejecuta acciones fuera del alcance.
- [ ] Informa errores y limitaciones sin inventar resultados.
- [ ] Genera entregables en las rutas definidas.

## 9. Referencias
- [VS Code — Custom Agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents)
- [Agent Skills](https://agentskills.io/specification)


## 10. Agent Orchestration

El agente decide qué trabajo hace falta y qué permisos tiene. Ante «diseña los CP»
termina tras el diseño. Ante «automatiza HU001» lee los CP existentes y pasa
directamente a Karate si son suficientes. Si falta un resultado esperado crítico,
detiene el caso y pide aclaración. La ejecución requiere un ambiente autorizado.

La composición usa documentos persistentes como interfaz entre Skills.
El generador conserva su restricción de no ejecutar HTTP. La Skill de Karate
consume el diseño, mantiene una matriz separada y devuelve evidencia al agente.
El agente distingue cobertura de diseño, implementación y ejecución.

## 11. Orquestación de pruebas continuas

Para una petición de ejecución diaria, el agente reutiliza los CP y el runner.
La Skill cicd-integration valida los parámetros antes de seleccionar el GitHub Environment.
La protección de PRD es independiente del tag elegido. Un resultado local acredita
el comportamiento del código. Para acreditar una ejecución remota se necesita el run de Actions.

## 12. Crear y comprobar un Custom Agent

1. Abre la raíz en un entorno compatible y crea un archivo con el nombre indicado en la sección 2. Copia la plantilla de la sección 4 y ajusta el YAML y el cuerpo. Evita duplicar el agente existente si solo cambia una Skill.
2. Establece qué puede decidir el agente, qué entregable debe producir y cuándo debe detenerse. Enlaza los procedimientos disponibles y limita el acceso a herramientas según la tarea. Usa como referencia el [agente del proyecto](quality-engineer.agent.md).
3. Abre una nueva conversación y selecciona el agente por su nombre. Si falta, revisa la ubicación y los delimitadores del frontmatter.
4. Prueba en modo lectura «Relaciona HU001 con sus CP sin modificar archivos». Comprueba que recupera CP001–CP004 y distingue la regla de CP004 de los criterios numerados.
5. Prueba una solicitud incompleta como «Automatiza un ID de formato inválido sin estado esperado». Debe identificar la ambigüedad y pedir aclaración. Revisa que no haya solicitudes externas ni cambios inesperados con `git status -sb`.
6. Registra la versión del cliente, solicitud, acciones observadas y resultado. Una suite verde de Maven solo comprueba los escenarios ejecutados.

[Inicio](../../README.md) · [Arquitectura](../../docs/architecture.md) · [Guía de Skills](../skills/README.md)

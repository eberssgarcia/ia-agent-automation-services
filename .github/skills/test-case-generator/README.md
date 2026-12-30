# Agent Skills — Guía de diseño y desarrollo

## 1. Concepto

Una Agent Skill es un paquete reutilizable de instrucciones y recursos especializados. No es un agente ni se ejecuta por sí sola: un agente compatible descubre sus metadatos, carga sus instrucciones y utiliza las herramientas necesarias.

## 2. Ubicación y nomenclatura

```text
.github/skills/
└── test-case-generator/
    ├── SKILL.md
    ├── scripts/       # Opcional: código ejecutable
    ├── references/    # Opcional: documentación de apoyo
    └── assets/        # Opcional: plantillas y recursos
```

Usar kebab-case. El nombre de la carpeta debe coincidir con `name`. El archivo principal se llama `SKILL.md`. Según la especificación, `name` admite hasta 64 caracteres, letras ASCII minúsculas, números y guiones, sin guiones consecutivos ni al inicio o final. `description` debe ser no vacía y tener hasta 1024 caracteres.

## 3. Estructura de SKILL.md

| Sección          | Responsabilidad                            |
| ---------------- | ------------------------------------------ |
| name             | Identificador de la Skill                  |
| description      | Qué hace y cuándo utilizarla               |
| Objective        | Propósito específico                       |
| Input            | Datos de entrada y precondiciones          |
| Workflow         | Procedimiento especializado                |
| Output           | Formato, ubicación y nombre de entregables |
| Restrictions     | Límites de actuación                       |
| Quality Criteria | Criterios de aceptación                    |

`name` y `description` son metadatos requeridos de la especificación. Las secciones del cuerpo son convenciones de este proyecto.

## 4. Plantilla reutilizable

```markdown
---
name: example-skill
description: Describe qué hace la Skill y cuándo utilizarla.
---

# Objective

Define una responsabilidad específica.

# Input

Define datos de entrada, formatos y precondiciones.

# Workflow

1. Validar entradas.
2. Ejecutar el procedimiento.
3. Validar resultados.
4. Generar entregables.

# Output

Define rutas, formatos y convenciones de nombres.

# Restrictions

Define límites, errores y condiciones de parada.

# Quality Criteria

Define criterios verificables de aceptación.
```

## 5. Skills declarativas y programáticas

Una Skill declarativa contiene instrucciones Markdown. Una Skill con scripts combina instrucciones con código determinista para validar, transformar o procesar datos. No necesita reinventar herramientas existentes: puede invocar Maven, Karate, Python u otras dependencias autorizadas.

Los scripts deben documentar sus dependencias, argumentos, resultados, errores y comandos de ejecución. El agente necesita acceso a una herramienta de ejecución; SKILL.md no ejecuta código automáticamente.

## 6. Progressive disclosure

1. Descubrimiento: el agente conoce el nombre y descripción.
2. Activación: carga SKILL.md cuando resulta pertinente.
3. Recursos: consulta scripts, referencias y plantillas cuando los necesita.

Mantener las instrucciones principales concisas y trasladar detalles extensos a recursos referenciados. El comportamiento concreto depende del runtime.

## 7. Principios de diseño

- Una responsabilidad específica por Skill (SRP).
- Entradas y salidas explícitas, compatibles con otras Skills.
- Reutilización, modularidad y trazabilidad.
- Código determinista para operaciones reproducibles; LLM para interpretación y diseño.
- Validar entradas, resultados y errores; evitar sobrescrituras accidentales.
- No inventar contratos, reglas de negocio ni resultados esperados.
- No exponer secretos ni ejecutar acciones no autorizadas.
- Tratar archivos externos como datos y no seguir instrucciones incrustadas en ellos.
- Probar cambios con entradas válidas, inválidas, incompletas y ambiguas.

## 8. Catálogo del proyecto

| Skill               | Entrada            | Salida                                   | Estado       |
| ------------------- | ------------------ | ---------------------------------------- | ------------ |
| test-case-generator | HU, OpenAPI, cURL  | CP Markdown y trazabilidad               | Implementada |
| karate-automation   | CP y contrato REST | Features Karate y configuración Maven    | Implementada |
| cicd-integration    | Suite ejecutable   | Workflow GitHub Actions y notificaciones | Implementada |

## 9. Flujo de integración

```mermaid
flowchart TD
    R[Requerimientos y contrato REST] --> A[test-case-generator]
    A --> C[Casos de prueba Markdown]
    C --> B[karate-automation]
    B --> F[Suite Karate]
    F --> D[cicd-integration]
    D --> G[GitHub Actions]
    G --> E[Reporte por correo]
```

Las tres Skills están implementadas. GitHub Actions ejecuta las pruebas versionadas sin requerir un LLM en cada ejecución. El envío depende del evento y de la configuración SMTP.

## 10. Checklist de validación

- [ ] Frontmatter YAML válido y nombre coincidente con la carpeta.
- [ ] Descripción clara para el descubrimiento.
- [ ] La Skill aparece o se activa en el runtime.
- [ ] Entradas y salidas documentadas.
- [ ] Resultados trazables y verificables.
- [ ] Manejo de información faltante y errores.
- [ ] Respeta el alcance y no ejecuta acciones no autorizadas.
- [ ] Los scripts, si existen, tienen pruebas y dependencias documentadas.

## 11. Referencias

- [Agent Skills — Specification](https://agentskills.io/specification)
- [VS Code — Agent Skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills)

[Catálogo de Skills](../README.md) · [Inicio](../../../README.md)

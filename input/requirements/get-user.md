# HU001 - Consultar usuario por ID

## User Story

Como consumidor de la API,
quiero consultar un usuario mediante su identificador,
para obtener su información personal.

## Service

- Base URL: https://jsonplaceholder.typicode.com
- Method: GET
- Endpoint: /users/{id}
- Authentication: None

## Acceptance Criteria

### AC001

Cuando se consulta un usuario existente,
el servicio debe responder HTTP 200.

### AC002

La respuesta exitosa debe contener:

- id: integer
- name: string
- username: string
- email: string

### AC003

Cuando se consulta un usuario inexistente,
el servicio debe responder HTTP 404.

## Test Data

- Existing user ID: 1
- Nonexistent user ID: 99999

## Business Rules

- El identificador permite localizar al usuario.
- La consulta no debe modificar información.

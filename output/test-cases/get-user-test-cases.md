# Get User Test Cases

## 1. Service Overview

- Requirement: HU001 - Consultar usuario por ID
- User Story: Como consumidor de la API, quiero consultar un usuario mediante su identificador, para obtener su información personal.
- Base URL: https://jsonplaceholder.typicode.com
- Method: GET
- Endpoint: /users/{id}
- Authentication: None
- Test Data:
  - Existing user ID: 1
  - Nonexistent user ID: 99999

## 2. Test Scope

### Included

- Successful lookup of an existing user.
- HTTP 200 response for an existing user.
- Response contract for `id`, `name`, `username`, and `email`.
- HTTP 404 response for a nonexistent user.
- Read-only behavior of the lookup.
- Traceability to HU001, AC001, AC002, AC003, and the documented business rules.

### Not Included

- Invalid path parameter formats or values.
- Authentication or authorization behavior.
- Query parameters.
- Request body validation.
- Exact response body values.
- Exact response body shape beyond the four fields required by AC002.
- HTTP behavior for IDs outside the documented test data.
- Automated test code.
- HTTP execution.

### Applied ISTQB Techniques

- Equivalence Partitioning: existing user ID versus nonexistent user ID.
- Decision Table Testing: user existence determines the documented HTTP status.
- Risk-Based Testing: response contract and read-only behavior are prioritized because they affect consumer integration and data integrity.
- Boundary Value Analysis: not applied because the requirement does not document minimum, maximum, or valid-range boundaries for the identifier.
- State Transition Testing: not applicable because the service is a stateless lookup.
- Error Guessing: not applied to undocumented invalid inputs because no expected HTTP status is defined.

## 3. Test Cases

### CP001 - Validar la consulta de un usuario existente

- Requirement ID: HU001
- Acceptance Criteria: AC001
- Description: Verify that an existing user ID returns HTTP 200.
- Priority: High
- Test Type: Functional / Positive
- Preconditions:
  - The service is available.
  - User ID 1 exists.
- HTTP Method: GET
- Endpoint: /users/1
- Test Data:
  - id: 1
- Test Steps:
  1. Send a GET request to `/users/1`.
  2. Observe the HTTP response status.
- Expected HTTP Status: 200
- Expected Result:
  - The service responds with HTTP 200.
- Automation Candidate: Yes
- Design Technique: Equivalence Partitioning / Decision Table Testing

### CP002 - Validar el contrato de respuesta de un usuario existente

- Requirement ID: HU001
- Acceptance Criteria: AC002
- Description: Verify that a successful response contains the required fields with their documented data types.
- Priority: High
- Test Type: Contract / Positive
- Preconditions:
  - The service is available.
  - User ID 1 exists.
- HTTP Method: GET
- Endpoint: /users/1
- Test Data:
  - id: 1
- Test Steps:
  1. Send a GET request to `/users/1`.
  2. Observe the HTTP response status.
  3. Parse the response body as JSON.
  4. Verify that `id`, `name`, `username`, and `email` are present.
  5. Verify the data type of each required field.
- Expected HTTP Status: 200
- Expected Result:
  - The response contains `id` as an integer.
  - The response contains `name` as a string.
  - The response contains `username` as a string.
  - The response contains `email` as a string.
- Automation Candidate: Yes
- Design Technique: Risk-Based Testing / Contract Validation

### CP003 - Validar la consulta de un usuario inexistente

- Requirement ID: HU001
- Acceptance Criteria: AC003
- Description: Verify that a nonexistent user ID returns HTTP 404.
- Priority: High
- Test Type: Functional / Negative
- Preconditions:
  - The service is available.
  - User ID 99999 does not exist.
- HTTP Method: GET
- Endpoint: /users/99999
- Test Data:
  - id: 99999
- Test Steps:
  1. Send a GET request to `/users/99999`.
  2. Observe the HTTP response status.
- Expected HTTP Status: 404
- Expected Result:
  - The service responds with HTTP 404.
- Automation Candidate: Yes
- Design Technique: Equivalence Partitioning / Decision Table Testing

### CP004 - Validar que la consulta no modifica el usuario

- Requirement ID: HU001
- Business Rule: La consulta no debe modificar información.
- Description: Verify that repeated lookups of the same existing user return an unchanged response.
- Priority: Medium
- Test Type: Functional / Data Integrity
- Preconditions:
  - The service is available.
  - User ID 1 exists.
  - The response for user ID 1 is stable.
- HTTP Method: GET
- Endpoint: /users/1
- Test Data:
  - id: 1
- Test Steps:
  1. Send a GET request to `/users/1`.
  2. Save the complete response body from the first request.
  3. Send a second GET request to `/users/1`.
  4. Compare the complete response body from the second request with the first response body.
- Expected HTTP Status: 200 for both requests
- Expected Result:
  - Both requests return HTTP 200.
  - The complete response body is unchanged between the two requests.
- Automation Candidate: Yes
- Design Technique: Risk-Based Testing

## 4. Traceability Matrix

| Test Case | Requirement | Acceptance Criterion / Business Rule | Endpoint | Coverage |
|---|---|---|---|---|
| CP001 | HU001 | AC001 - Existing user responds HTTP 200 | /users/1 | Covered |
| CP002 | HU001 | AC002 - Successful response contains required fields and types | /users/1 | Covered |
| CP003 | HU001 | AC003 - Nonexistent user responds HTTP 404 | /users/99999 | Covered |
| CP004 | HU001 | Business Rule - The lookup does not modify information | /users/1 | Covered |
| CP001 / CP003 | HU001 | Business Rule - The identifier locates the user | /users/{id} | Covered |

### Requirements Without Coverage

- None of the documented acceptance criteria are without coverage.
- No additional documented requirement is without coverage.
- Invalid identifier behavior is not covered because the requirement does not define the accepted path parameter format or the expected HTTP status.

## 5. Risks and Observations

### Risks

- The identifier type and valid range are not documented. Boundary Value Analysis cannot be applied without minimum, maximum, or valid-range information.
- The path parameter format is not documented. Invalid formats cannot be tested with a defined expected status.
- The response body is not documented beyond the four required fields. Exact values and additional fields cannot be asserted.
- The response body for HTTP 404 is not documented. The test verifies only the documented status.
- The requirement does not define whether the response body must be exact or whether additional fields are allowed.
- The requirement does not define a mechanism to verify persisted data changes. CP004 compares repeated GET responses but does not prove that no other internal state changed.

### Observations

- AC001 and AC002 both concern a successful lookup, but they are covered by separate test cases to keep status validation and contract validation independent.
- AC003 uses the documented nonexistent ID 99999.
- The response `id` field is documented as integer, but the path parameter type is not explicitly documented.
- Authentication is documented as None.
- The service is external to the repository. No HTTP request was executed.
- The test cases are prepared for later automation but contain no automation code.

### Assumptions

- User ID 1 exists in the test environment because it is documented as an existing user ID.
- User ID 99999 does not exist in the test environment because it is documented as a nonexistent user ID.
- A repeated GET for the same existing user returns a stable response for CP004.
- JSON response parsing is available in the later automation tool.

## 6. Test Coverage Summary

| Requirement Item | Test Cases | Coverage Status |
|---|---|---|
| AC001 - Existing user responds HTTP 200 | CP001 | Covered |
| AC002 - Successful response has required fields and types | CP002 | Covered |
| AC003 - Nonexistent user responds HTTP 404 | CP003 | Covered |
| Business Rule - Identifier locates the user | CP001, CP003 | Covered |
| Business Rule - Lookup does not modify information | CP004 | Covered |
| Invalid identifier format or range | None | Not covered - expected behavior not documented |
| Authentication / authorization | None | Not applicable - authentication is documented as None |

### Coverage Totals

- Documented acceptance criteria: 3
- Acceptance criteria covered: 3
- Acceptance criteria coverage: 100%
- Documented business rules: 2
- Business rules covered: 2
- Business rules coverage: 100%
- Test cases generated: 4
- Automation candidates: 4
- HTTP requests executed: 0

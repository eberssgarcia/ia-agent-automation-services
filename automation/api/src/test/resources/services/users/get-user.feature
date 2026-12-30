@ignore
Feature: Consultar un usuario

  Scenario: GET /users/{id}
    Given url baseUrl
    And path 'users', userId
    When method get

@ignore
Feature: __OPERATION__

  Scenario: Consultar por identificador
    Given url baseUrl
    And path '__RESOURCE__', resourceId
    When method get

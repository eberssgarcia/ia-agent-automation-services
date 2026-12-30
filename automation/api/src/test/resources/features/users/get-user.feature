@HU001 @get-user @regression
Feature: Consultar usuario por ID

  Background:
    * def ids = read('classpath:test-data/users/ids.json')
    * def getUser = read('classpath:services/users/get-user.feature')

  @CP001 @AC001 @smoke
  Scenario: Consultar usuario existente
    When def result = call getUser { userId: '#(ids.existing)' }
    Then match result.responseStatus == 200

  @CP002 @AC002
  Scenario: Validar campos obligatorios y tipos
    When def result = call getUser { userId: '#(ids.existing)' }
    Then match result.responseStatus == 200
    And match result.response contains read('classpath:schemas/users/user.json')

  @CP003 @AC003 @negative
  Scenario: Consultar usuario inexistente
    When def result = call getUser { userId: '#(ids.missing)' }
    Then match result.responseStatus == 404

  @CP004
  Scenario: Comparar dos consultas del mismo usuario
    When def first = call getUser { userId: '#(ids.existing)' }
    Then match first.responseStatus == 200
    When def second = call getUser { userId: '#(ids.existing)' }
    Then match second.responseStatus == 200
    And match second.response == first.response

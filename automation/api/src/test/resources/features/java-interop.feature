@local
Feature: Interoperabilidad con Java

  Scenario: Crear identificadores y correos de prueba
    * def RandomUtils = Java.type('com.qea.utils.RandomUtils')
    * def transactionId = RandomUtils.generateUUID()
    * def email = RandomUtils.generateEmail()
    * match transactionId == '#uuid'
    * match email == '#regex qa[+][0-9a-f-]{36}@example[.]invalid'

@__REQUIREMENT__ @__OPERATION__ @regression
Feature: __FUNCTION__

  @__CP__ @__AC__
  Scenario: __EXPECTED_BEHAVIOR__
    Given def data = read('classpath:test-data/__DOMAIN__/__DATA__.json')
    When def result = call read('classpath:services/__DOMAIN__/__OPERATION__.feature') { resourceId: '#(data.id)' }
    Then match result.responseStatus == __STATUS__

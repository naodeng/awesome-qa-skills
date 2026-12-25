Feature: Cart quantities
  @smoke
  Scenario Outline: Update the cart
    Given an empty cart
    When I add <units> units
    Then the cart contains <expected> units

    Examples:
      | units | expected |
      | 2     | 2        |
      | 0     | 0        |

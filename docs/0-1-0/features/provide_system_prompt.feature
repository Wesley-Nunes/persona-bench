Feature: Provide a system prompt
  As a user
  I want to provide an optional system prompt
  So that I can customize the instructions given to the model

  Scenario: Provide a system prompt
    Given the user has selected a model
    When the user provides a system prompt
    Then the system prompt should be included in the model input


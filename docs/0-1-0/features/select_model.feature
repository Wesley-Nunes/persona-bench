Feature: Select a model
  As a user
  I want to see the available models
  So that I can select which model to run inference against

  Scenario: Display available models
    Given the application has a predefined model configuration list
    When the user queries the available models
    Then the application should display the available models

  Scenario: Select an available model
    Given the application displays the available models
    When the user selects an available model
    Then the selected model should be available for the inference

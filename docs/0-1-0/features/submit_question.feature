Feature: Submit a question
  As a user
  I want to submit a question to the selected model
  So that I can request a response from it

  Scenario: Submit a question for inference
    Given the user has selected a model
    And the user has optionally provided a system prompt
    When the user submits a question
    Then the question should be passed to the selected model
    And the application should perform a single inference

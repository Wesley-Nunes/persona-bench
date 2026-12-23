Feature: Receive the model response
  As a user
  I want to see the model's generated response
  So that I can review the answer to my question

  Scenario: Display the generated response
    Given the selected model has generated a response
    When inference is completed
    Then the generated response should be printed to standard output

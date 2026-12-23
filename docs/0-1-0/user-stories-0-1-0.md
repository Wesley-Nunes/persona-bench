# User Stories: Persona Bench — v0.1.0

## US-01 — Select a model

**As a user,**  
I want to see the available models,  
So that I can select which model to run inference against.

**Acceptance criteria:**

- The application displays the models available in the predefined configuration list.
- The user can select one model.
- The selected model is used for the inference.

## US-02 — Provide a system prompt

**As a user,**  
I want to provide an optional system prompt,  
So that I can customize the instructions given to the model.

**Acceptance criteria:**

- The user can provide a system prompt before inference.
- The system prompt is optional.
- When provided, the system prompt is included in the model input.
- When omitted, the model runs without a user-provided system prompt.

## US-03 — Submit a question

**As a user,**  
I want to submit a question to the selected model,  
So that I can request a response from it.

**Acceptance criteria:**

- The user can provide one question per execution.
- The question is passed to the selected model.
- The application performs a single inference.

## US-04 — Receive the model response

**As a user,**  
I want to see the model's generated response,  
So that I can review the answer to my question.

**Acceptance criteria:**

- The selected model is loaded using Hugging Face Transformers.
- The model is loaded using 8-bit quantization with bitsandbytes.
- Text generation uses greedy decoding.
- The generated response is printed to standard output.

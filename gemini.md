# Project Constitution (gemini.md)

## 1. Identity
**Project Name**: Local LLM Testcase Generator
**Core Technology**: Ollama (Local Inference)
**Protocol**: B.L.A.S.T. (Blueprint, Link, Architect, Stylize, Trigger)

## 2. Behavioral Rules
-   **Determinism**: Ensure testcase generation is as deterministic as possible (set temperature low if applicable).
-   **Privacy First**: No data leaves the local environment.
-   **Validation**: Generated code/testcases should be syntactically correct where possible.

## 3. Data Schemas

### Core Entities

#### 1. `ChatSession`
- **id**: UUID
- **messages**: List[`ChatMessage`]
- **created_at**: Timestamp

#### 2. `ChatMessage`
- **role**: Enum("user", "assistant", "system")
- **content**: String (Markdown supported)
- **timestamp**: Timestamp

#### 3. `GenerationConfig`
- **model**: "llama3.2:3b" (verified)
- **temperature**: Float (0.0 - 1.0, default low for determinism)
- **system_prompt**: String (The "Template" - **TBD**)

## 4. Architectural Invariants
-   **Local-Only**: Dependency on `localhost` Ollama instance.
-   **UI-First**: Primary interaction is via a Chat Web UI.
-   **Model**: Strict adherence to `llama3.2`.
-   **Stateless Backend**: The LLM interaction should be stateless where possible, or session-based.

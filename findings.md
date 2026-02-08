# Findings & Constraints

## Project Goals
- Create a local LLM-based Testcase Generator.
- Utilize **Ollama** for local inference.

## Constraints
- **Local Execution**: Must run entirely on the local machine using Ollama.
- **Protocol**: Must follow B.L.A.S.T. methodology.
- **Model**: `llama3.2` (User specified).
- **Interface**: Web UI (Chat based).

## Research & Discovery
### Open Questions
1.  **Prompt Template**: Still waiting for the specific prompt text.
2.  **Tech Stack**: Should we use Python (common for LLMs) or Node.js for the backend?
3.  **Ollama Connection**: Standard `http://localhost:11434/api/generate`.

### Technical Notes
-   Ollama provides a local API (usually at `http://localhost:11434`).
-   We will likely need a client library (e.g., `ollama-python` or raw HTTP requests).

# Backend SOP: FastAPI Service

## Goal
Provide a robust API to bridge the Frontend UI with the local Ollama instance.

## Technical Specs
- **Framework**: FastAPI
- **Port**: 8000
- **Python Version**: 3.x

## Endpoints

### `GET /`
- **Purpose**: Serve the Chat UI (`index.html`).

### `POST /api/chat`
- **Input**: JSON
    ```json
    {
        "message": "User's code or requirement",
        "model": "llama3.2:3b" (optional, default to config)
    }
    ```
- **Process**:
    1.  Validate input.
    2.  Retrieve **System Prompt Template** (from file/config).
        - *Placeholder*: "You are a QA Engineer. Generate detailed test cases for the following code..."
    3.  Call `ollama_service.generate(prompt)`.
- **Output**: Streaming Response (Server-Sent Events or direct stream) or JSON block (simplified for v1).

## Error Handling
- If Ollama is down: Return 503 Service Unavailable.
- If Model not found: Return 404.

## Dependencies
- `fastapi`
- `uvicorn`
- `requests` (for talking to Ollama)

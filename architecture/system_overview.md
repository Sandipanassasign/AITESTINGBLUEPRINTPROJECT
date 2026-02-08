# System Architecture: Local LLM Testcase Generator

## Overview
This system is a local web application that allows users to generate test cases for their code using a local Ollama instance (`llama3.2:3b`).

## 3-Layer Architecture

### Layer 1: Presentation (Frontend)
- **Tech**: HTML5, CSS3, Vanilla JavaScript (or lightweight framework like Alpine.js).
- **Responsibility**: 
    - Render Chat UI.
    - Capture user input (code snippets/requirements).
    - Display streaming response from Backend.
- **State**: Transitory client-side state.

### Layer 2: Application Logic (Backend)
- **Tech**: Python (FastAPI).
- **Responsibility**:
    - Serve static frontend files.
    - Expose API endpoints (`POST /generate`).
    - Manage "Session" context (if multi-turn).
    - Construct the final prompt (System Prompt + User Input).
- **Components**:
    - `main.py`: App entry point.
    - `ollama_client.py`: Wrapper around Ollama API.

### Layer 3: Model Inference (Ollama)
- **Tech**: Ollama process running locally.
- **Responsibility**: 
    - execute `llama3.2:3b`.
    - Return generated tokens.

## Data Flow
1.  **User** enters text/code in Web UI -> Click Send.
2.  **Frontend** sends POST request to `http://localhost:8000/api/chat`.
3.  **Backend** receives request:
    - Loads **System Prompt** (The "Template").
    - Combines System Prompt + User Message.
    - Calls **Ollama** API (`/api/generate` or `/api/chat`).
4.  **Ollama** generates text data.
5.  **Backend** streams response back to Frontend.
6.  **Frontend** renders Markdown response.

## File Structure Plan
```
.
├── app/
│   ├── static/
│   │   ├── index.html
│   │   ├── style.css
│   │   └── script.js
│   ├── main.py        (FastAPI)
│   └── ollama_service.py
├── tools/             (Utility scripts)
├── architecture/      (SOPs)
└── .env
```

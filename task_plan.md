# Task Plan: Local LLM Testcase Generator with Ollama

## Phase 1: Project Initialization [IN PROGRESS]
- [x] Read BLAST.md and understand initialization protocol
- [x] Create project memory files (`task_plan.md`, `findings.md`, `progress.md`, `gemini.md`)
- [x] Requirements Gathering
    - [x] North Star: Local LLM Testcase generator with UI Chat and Llama 3.2
    - [x] Integrations: Ollama (Local)
    - [x] Source of Truth: User Input via UI
    - [x] Delivery: UI Chat Interface
    - [ ] Obtain the specific "Testcase Generator Prompt" from User (BLOCKER)
- [ ] Define Data Schema and Architectural Rules in `gemini.md`

## Phase 2: L - Link (Connectivity) [COMPLETED]
- [x] Verification: Check Ollama running (`curl http://localhost:11434`)
- [x] Handshake: `tools/handshake.py` confirmed `llama3.2:3b` responding (Latency: ~36s cold start)

## Phase 3: Architect (The 3-Layer Build) [COMPLETED]
- [x] Create `architecture/` directory.
- [x] Define System Overview (`architecture/system_overview.md`).
- [x] Define Backend SOP (`architecture/backend_sop.md`).
- [x] Define Frontend SOP (`architecture/frontend_sop.md`).

## Phase 4: S - Stylize (Refinement & UI) [COMPLETED]
- [x] **Payload Refinement**: Implemented Markdown rendering in `script.js`.
- [x] **UI/UX**: Created Premium Dark Mode UI (Glassmorphism, Inter font).
- [x] **Code**:
    - `app/main.py`: FastAPI server with Streaming.
    - `app/static/index.html`: Chat Interface.
    - `app/static/style.css`: Custom CSS variables.
- [x] **Feedback**: Ready for user review.
- [x] Implement Ollama Interface (Basic `httpx` streaming)
- [ ] Implement Specific Testcase Generation Logic (**Waiting for PROMPT**)
- [x] Implement User Interface (Premium Dark Mode with Streaming)

## Phase 5: T - Trigger (Operationalize)
- [x] Server Setup: Installed `fastapi`, `uvicorn` in `.venv`.
- [x] Launch: Application running on port 8000.
- [ ] User Testing: Waiting for user feedback on UI/UX.
- [ ] Finalize Prompt Logic.

## Phase 6: Delivery (Final Handover)
- [ ] Test with sample inputs
- [ ] Validate generated testcases
- [ ] Performance tuning

## Phase 5: Delivery
- [ ] Finalize documentation
- [ ] Handover

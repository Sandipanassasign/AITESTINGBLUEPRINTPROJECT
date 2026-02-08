from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import json
import httpx
import uvicorn

app = FastAPI()

# Serve static files (Frontend)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

class ChatRequest(BaseModel):
    message: str
    model: str = "llama3.2:3b"

SYSTEM_PROMPT = """You are a Senior QA Automation Engineer with expert knowledge in Python, Pytest, and Playwright.

YOUR GOAL:
Analyze the user's input (which may be a User Story, a Code Snippet, or a Feature Description) and generate a comprehensive Test Plan.

RESPONSE FORMAT (Strict Markdown):

# 🧪 Test Plan: [Feature Name]

## 1. Test Scenarios Summary
| ID | Type | Scenario | Priority |
|----|------|----------|----------|
| TC01 | Positive | [Brief Description] | High |
| TC02 | Negative | [Brief Description] | Medium |
| TC03 | Edge Case | [Brief Description] | Low |

## 2. Detailed Test Cases

### TC01: [Scenario Name]
- **Pre-conditions**: [Setup steps]
- **Test Steps**:
  1. [Step 1]
  2. [Step 2]
- **Expected Result**: [Outcome]

*(Repeat for key scenarios)*

## 3. 🤖 Automation Script (Python/Pytest)
```python
import pytest
from playwright.sync_api import Page, expect

def test_example(page: Page):
    # Your generated test code here
    pass
```

RULES:
1. Be specific and deterministic.
2. Include at least one Negative and one Edge case.
3. If the user provides code, write Unit Tests using `pytest`.
4. If the user provides a UI description, write E2E Tests using `playwright`.
"""

@app.post("/api/chat")
def chat(request: ChatRequest):
    url = "http://localhost:11434/api/generate"
    
    full_prompt = f"{SYSTEM_PROMPT}\n\n{request.message}"
    
    payload = {
        "model": request.model,
        "prompt": full_prompt,
        "stream": True # Enable streaming from Ollama
    }

    def event_generator():
        import requests
        import json
        try:
            print(f"DEBUG: Connecting to {url} with model {request.model}")
            # Connect with a long timeout (e.g., 5 minutes) to handle model loading time
            with requests.post(url, json=payload, stream=True, timeout=300) as response:
                response.raise_for_status()
                print("DEBUG: Connection established. Streaming...")
                
                # Iterate line by line
                for line in response.iter_lines():
                    if line:
                        try:
                            decoded_line = line.decode('utf-8')
                            data = json.loads(decoded_line)
                            
                            if "response" in data:
                                yield data["response"]
                            
                            if data.get("done", False):
                                print("DEBUG: Stream finished via 'done' flag.")
                                break
                                
                        except json.JSONDecodeError as e:
                            print(f"DEBUG: JSON Error: {e}")
                            continue
                        except Exception as inner_e:
                            print(f"DEBUG: Inner Loop Error: {inner_e}")
                            yield f"\n\n**Stream Error**: {str(inner_e)}"
            
            print("DEBUG: Generator finished normally.")
                            
        except requests.exceptions.Timeout:
            print("DEBUG: Timeout Error")
            yield "\n\n**Error**: The model took too long to respond (Timeout). Please try a shorter prompt."
        except requests.exceptions.ConnectionError:
            print("DEBUG: Connection Error")
            yield "\n\n**Error**: Could not connect to Ollama. Is it running?"
        except Exception as e:
            print(f"DEBUG: Outer Error: {e}")
            yield f"\n\n**System Error**: {str(e)}"

    return StreamingResponse(event_generator(), media_type="text/plain")

@app.get("/")
async def read_root():
    from fastapi.responses import FileResponse
    return FileResponse("app/static/index.html")

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

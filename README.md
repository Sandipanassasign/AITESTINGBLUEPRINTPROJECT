# 🧪 Local LLM Testcase Generator

A premium, privacy-focused web application that generates comprehensive software test cases using a **local LLM** (Ollama). No data leaves your machine.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features
- **100% Local**: Runs on your machine using Ollama (`llama3.2`).
- **Premium UI**: Interactive dark mode with "Copy Code" functionality.
- **Structured Output**: Generates Markdown tables, detailed steps, and `pytest`/`playwright` automation scripts.
- **Robust Backend**: Python FastAPI with synchronous streaming for stability.

---

## 🚀 Step-by-Step Setup Guide

### 1. Prerequisites
- **Ollama**: Download and install from [ollama.com](https://ollama.com).
- **Python**: Version 3.10 or higher.
- **Git**: To clone the repository.

### 2. Pull the Model
Open your terminal and pull the required model:
```bash
ollama pull llama3.2:3b
```
*(You can run `curl http://localhost:11434` to verify Ollama is running)*.

### 3. Clone the Repository
```bash
git clone https://github.com/Sandipanassasign/AITESTINGBLUEPRINTPROJECT.git
cd AITESTINGBLUEPRINTPROJECT
```

### 4. Create a Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 5. Install Dependencies
```bash
pip install fastapi uvicorn requests
```

### 6. Run the Application
Start the backend server:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 7. Use the Generator
1.  Open your browser to: **[http://localhost:8000](http://localhost:8000)**
2.  Type a request (e.g., *"Write test cases for a login page"*).
3.  Watch the test plan stream in real-time!

---

## 📂 Project Structure
```
.
├── app/
│   ├── main.py            # FastAPI Backend (Logic & Prompting)
│   └── static/            # Frontend Assets
│       ├── index.html     # Chat Interface
│       ├── style.css      # Premium Dark Theme Styles
│       └── script.js      # Frontend Logic
├── architecture/          # Technical SOPs
├── tools/                 # Utility scripts (handshake.py)
└── README.md
```

## 🛠 Troubleshooting
- **Network Error**: Ensure Ollama is running (`ollama serve`).
- **Timeout**: The first request might be slow as the model loads into memory. The app has a 5-minute timeout buffer.

---
**Built with B.L.A.S.T. Protocol** 🚀

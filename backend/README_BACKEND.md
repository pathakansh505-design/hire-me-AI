# Backend Setup & Fix Summary

## Issues Fixed

### 1. `backend/chatbot.py` - Problematic Input Blocking Import
**Before:** The script had `question = input("Ask a question about Ansh: ")` on line 239, which would block execution and prompt for terminal input whenever the module was imported.

**After:** Removed the `input()` line. The `ask_llm()` function is now clean and ready to be called programmatically.

### 2. `backend/main.py` - Missing `/api/chat` Endpoint
**Before:** No endpoint existed for the frontend chat drawer to communicate with the Groq AI.

**After:** Added `@app.post("/api/chat")` endpoint that:
- Accepts POST requests with JSON `{"question": "..."}`
- Uses the resume data from `chatbot.py`
- Returns AI-generated answers grounded in the resume
- Includes proper fallback if information isn't available

### 3. Backend Code Cleanup
- Fixed duplicate imports (`from pypdf import PdfReader` appeared twice)
- Removed leftover commented code
- Fixed variable naming consistency
- Made `ask_llm()` function properly functional

## How to Run the Backend

### Option 1: Using the project's virtual environment

```bash
# From the hiremeai root directory
cd C:\Users\acer\padho_with_om\week2\hiremeai

# Activate the venv (if using uv)
.\backend\.venv\Scripts\activate

# Install dependencies (already in pyproject.toml)
pip install -e .

# Start the server
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### Option 2: Direct uvicorn startup

```bash
# From the backend directory
cd C:\Users\acer\padho_with_om\week2\hiremeai\backend

# If using uv
.\.venv\Scripts\activate

# Start the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Root endpoint - returns basic status |
| `/api/chat` | POST | AI chat endpoint - sends question, gets AI response |

### `/api/chat` Request Format
```json
{
  "question": "What's your best project?"
}
```

### `/api/chat` Response Format
```json
{
  "answer": "Ansh's best project is TaskTrack, a task management web app built with Python, Flask, SQLite, HTML, CSS, and JavaScript...",
  "sources": ["ansh_resume"]
}
```

## Testing the Backend Manually

You can test the endpoints using curl or any HTTP client:

```bash
# Test root endpoint
curl http://localhost:8000/

# Test chat endpoint
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What's your best project?"}'
```

## Frontend Integration

The frontend (`frontend/script.js`) is already configured to call:
```
fetch('http://localhost:8000/api/chat', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({ question: question })
})
```

## Dependencies

All dependencies are listed in `pyproject.toml`:
- fastapi
- groq
- pydantic
- pypdf
- python-dotenv
- uvicorn

Make sure your `.env` file has:
```
GROQ_API_KEY=your_groq_api_key_here
```

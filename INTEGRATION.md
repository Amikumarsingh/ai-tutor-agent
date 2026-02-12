# AI Tutor Integration Guide

## Files Needed

### Minimal Setup (Python Module):
```
your_project/
├── ai_engine.py          # Copy from backend/
├── requirements.txt      # Copy from backend/
└── .env                  # Configure API keys
```

### Full API Setup:
```
your_project/
├── backend/
│   ├── ai_engine.py
│   ├── main.py
│   ├── requirements.txt
│   └── .env
```

## Setup Steps

1. **Copy files to your project**
   ```bash
   cp backend/ai_engine.py your_project/
   cp backend/requirements.txt your_project/
   cp backend/.env.example your_project/.env
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure .env**
   ```
   OPENAI_API_KEY=your_actual_key
   OPENAI_API_BASE=https://openrouter.ai/api/v1
   OPENAI_MODEL=openai/gpt-3.5-turbo
   ```

4. **Use in your code**
   ```python
   from ai_engine import generate_tutoring_response, generate_quiz
   
   answer = generate_tutoring_response("Math", "Beginner", "What is algebra?", "Text-based", "Beginner", "English")
   quiz = generate_quiz("Physics", "Intermediate", 5, False)
   ```

## API Integration (Optional)

If using as microservice:

1. **Start backend**
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

2. **Call from your app**
   ```python
   import requests
   r = requests.post("http://localhost:8000/tutor", json={...})
   ```

## Dependencies

- `openai` - AI model client
- `python-dotenv` - Environment config
- `httpx` - HTTP client for OpenAI

Optional (for API):
- `fastapi` - Web framework
- `uvicorn` - ASGI server

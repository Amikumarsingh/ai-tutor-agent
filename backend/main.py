from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
from ai_engine import generate_tutoring_response, generate_quiz

app = FastAPI(title="AI Tutor API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

class TutorRequest(BaseModel):
    subject: str
    level: str
    question: str
    learning_style: str = "Text-based"
    background: str = "Unknown"
    language: str = "English"

class QuizRequest(BaseModel):
    subject: str
    level: str
    num_questions: int = Field(5, ge=1, le=10)
    reveal_format: Optional[bool] = True

@app.post("/tutor")
async def tutor_endpoint(data: TutorRequest):
    try:
        result = generate_tutoring_response(
            data.subject, data.level, data.question,
            data.learning_style, data.background, data.language
        )
        return {"response": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/quiz")
async def quiz_endpoint(data: QuizRequest):
    try:
        result = generate_quiz(
            data.subject, data.level,
            data.num_questions, data.reveal_format
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "healthy"}

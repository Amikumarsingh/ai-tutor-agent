import os
import json
import re
import logging
import httpx
from openai import OpenAI
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://openrouter.ai/api/v1")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "openai/gpt-3.5-turbo")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found")

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_API_BASE,
    http_client=httpx.Client(headers={
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "HTTP-Referer": "http://localhost:8000",
        "Content-Type": "application/json"
    })
)

def generate_tutoring_response(subject, level, question, learning_style, background, language):
    prompt = f"""Provide a clear explanation for this question:
Subject: {subject}
Level: {level}
Question: {question}
Learning Style: {learning_style}
Background: {background}
Language: {language}

Give a well-structured response."""

    try:
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise

def generate_quiz(subject, level, num_questions=5, reveal_answer=True):
    prompt = f"""Create {num_questions} multiple-choice questions about {subject} for {level} level.

Format as JSON:
[
  {{
    "question": "Question text",
    "options": ["A", "B", "C", "D"],
    "correct_answer": "A",
    "explanation": "Why this is correct"
  }}
]"""

    try:
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        
        content = response.choices[0].message.content
        json_match = re.search(r'\[[\s\S]*\]', content)
        
        if json_match:
            quiz_data = json.loads(json_match.group(0))
        else:
            quiz_data = json.loads(content)
        
        if reveal_answer:
            return {
                "quiz": quiz_data,
                "formatted_quiz": create_html_quiz(quiz_data)
            }
        return {"quiz": quiz_data}
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise

def create_html_quiz(quiz_data):
    html = """<!DOCTYPE html>
<html>
<head>
<style>
body { font-family: Arial; background: #121212; color: white; padding: 20px; }
.question { margin: 20px 0; padding: 20px; background: #1e1e2f; border-radius: 10px; }
.option { margin: 10px 0; padding: 12px; background: #2d2d44; border-radius: 6px; cursor: pointer; }
.option:hover { background: #3a3a5a; }
.reveal-btn { background: #2196f3; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; margin-top: 10px; }
.answer { display: none; margin-top: 15px; padding: 15px; background: #1a237e; border: 2px solid #ffeb3b; border-radius: 8px; }
.correct { background: #1b5e20 !important; }
.incorrect { background: #b71c1c !important; }
</style>
</head>
<body>
<h2 style="text-align: center; color: #2196f3;">Quiz</h2>
"""
    
    for i, q in enumerate(quiz_data, 1):
        correct_idx = q["options"].index(q["correct_answer"]) if q["correct_answer"] in q["options"] else 0
        
        html += f"""<div class="question">
<h3>Question {i}</h3>
<p>{q["question"]}</p>
<div>"""
        
        for j, opt in enumerate(q["options"]):
            html += f'<div class="option" id="opt-{i}-{j}" onclick="select({i},{j},{str(j==correct_idx).lower()})">{opt}</div>'
        
        html += f"""</div>
<button class="reveal-btn" onclick="show({i})">Show Answer</button>
<div class="answer" id="ans-{i}">
<strong>Correct: {q["correct_answer"]}</strong>
<p>{q.get("explanation", "")}</p>
</div>
</div>"""
    
    html += """
<script>
function select(q, o, correct) {
    document.getElementById('opt-'+q+'-'+o).className = 'option ' + (correct ? 'correct' : 'incorrect');
    if (!correct) show(q);
}
function show(q) {
    document.getElementById('ans-'+q).style.display = 'block';
}
</script>
</body>
</html>"""
    
    return html

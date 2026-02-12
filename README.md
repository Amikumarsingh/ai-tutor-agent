# AI Tutor & Quiz Generator

An intelligent tutoring system that generates personalized quizzes and provides educational support through AI.

## Features

- Interactive quiz generation with multiple difficulty levels
- Personalized tutoring responses based on learning preferences
- Support for multiple subjects and languages
- Web-based interface built with Streamlit
- RESTful API backend using FastAPI



## Setup

1. Create virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables in `.env` file

## Running the Application

1. Start backend server:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

2. Launch frontend:
   ```bash
   cd frontend
   streamlit run app.py
   ```

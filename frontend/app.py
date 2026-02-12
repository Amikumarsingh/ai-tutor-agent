import streamlit as st
import requests
import uuid
from streamlit.components.v1 import html

st.set_page_config(page_title="AI Tutor", layout="wide")

API_URL = "http://127.0.0.1:8000"

st.title("AI Tutor & Quiz Generator")

with st.sidebar:
    st.header("Settings")
    subject = st.selectbox("Subject", ["Mathematics", "Physics", "Computer Science", "History", "Biology", "Programming"])
    level = st.selectbox("Level", ["Beginner", "Intermediate", "Advanced"])
    learning_style = st.selectbox("Learning Style", ["Visual", "Text-based", "Hands-on"])
    language = st.selectbox("Language", ["English", "Hindi", "Spanish", "French"])
    background = st.selectbox("Background", ["Beginner", "Some knowledge", "Experienced"])
    
    if st.button("Check Connection"):
        try:
            r = requests.get(f"{API_URL}/health")
            st.success("Connected" if r.status_code == 200 else "Error")
        except:
            st.error("Cannot connect")

tab1, tab2 = st.tabs(["Ask Question", "Take Quiz"])

with tab1:
    st.header("Ask a Question")
    question = st.text_area("Your question:", "Explain Newton's Second Law")
    
    if st.button("Get Answer"):
        try:
            r = requests.post(f"{API_URL}/tutor", json={
                "subject": subject,
                "level": level,
                "learning_style": learning_style,
                "language": language,
                "background": background,
                "question": question
            })
            if r.status_code == 200:
                st.success("Answer:")
                st.markdown(r.json().get("response", "No response"))
            else:
                st.error(f"Error: {r.text}")
        except Exception as e:
            st.error(f"Error: {str(e)}")

with tab2:
    st.header("Generate Quiz")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        num_questions = st.slider("Questions", 1, 10, 5)
    with col2:
        quiz_btn = st.button("Generate", use_container_width=True)
    
    if quiz_btn:
        with st.spinner("Generating..."):
            try:
                r = requests.post(f"{API_URL}/quiz", json={
                    "subject": subject,
                    "level": level,
                    "num_questions": num_questions,
                    "reveal_format": True
                })
                
                if r.status_code == 200:
                    data = r.json()
                    st.success("Quiz ready!")
                    
                    if "formatted_quiz" in data and data["formatted_quiz"]:
                        html(data["formatted_quiz"], height=num_questions * 300)
                    elif "quiz" in data:
                        for i, q in enumerate(data["quiz"]):
                            with st.expander(f"Q{i+1}: {q['question']}", expanded=True):
                                sid = str(uuid.uuid4())
                                selected = st.radio("Answer:", q["options"], key=f"q_{sid}", index=None)
                                
                                if st.button("Check", key=f"c_{sid}"):
                                    if selected == q["correct_answer"]:
                                        st.success(f"Correct! {q.get('explanation', '')}")
                                    else:
                                        st.error(f"Wrong. Answer: {q['correct_answer']}")
                else:
                    st.error(f"Error: {r.text}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.markdown("---")
st.markdown("AI Learning Assistant")

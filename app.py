
import streamlit as st
from chatbot import ask_gemini
from learning_tools import show_study_tips, generate_quiz

st.set_page_config(page_title="AI Student Chatbot")
st.title("🎓 AI Chatbot for Students")

menu = st.sidebar.selectbox("Choose Feature",
    ["AI Chatbot", "Study Tips", "Quiz Generator"])

if menu == "AI Chatbot":
    st.header("💬 Ask Questions")
    question = st.chat_input("Type your question...")
    if question:
        st.chat_message("user").write(question)
        answer = ask_gemini(question)
        st.chat_message("assistant").write(answer)

elif menu == "Study Tips":
    show_study_tips()

elif menu == "Quiz Generator":
    generate_quiz()

st.divider()
st.caption("AI Student Chatbot | Python + Gemini")
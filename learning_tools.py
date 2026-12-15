#24014119-197


import random
import streamlit as st

tips = [
    "Make a daily timetable.",
    "Take short breaks.",
    "Revise your lessons.",
    "Practice questions daily."
]

quizzes = {
    "Python": ("Which symbol starts a comment?", ["//", "#", "/*"], "#"),
    "Science": ("Which is the Red Planet?", ["Earth", "Mars", "Venus"], "Mars"),
    "Computer": ("What does CPU stand for?",
                 ["Central Processing Unit", "Computer Unit", "Program Unit"],
                 "Central Processing Unit")
}

def show_study_tips():
    st.subheader("📚 Study Tips")
    if st.button("Show Tip"):
        st.success(random.choice(tips))
    for tip in tips:
        st.write("✅", tip)

def generate_quiz():
    st.subheader("📝 Quiz Generator")
    subject = st.selectbox("Choose Subject", list(quizzes.keys()))
    question, options, answer = quizzes[subject]
    st.write(question)
    choice = st.radio("Select Answer", options)

    if st.button("Submit Answer"):
        if choice == answer:
            st.success("Correct Answer!")
        else:
            st.error("Wrong Answer!")
            st.info("Correct answer: " + answer)

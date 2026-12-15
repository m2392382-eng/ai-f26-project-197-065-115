
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None

def ask_gemini(question):
    if not client:
        return "Gemini API key is missing. Check your .env file."

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""
            You are a helpful AI student assistant.
            Explain topics in simple English.
            Help with Mathematics, Science, English,
            Computer Science and Programming.
            Give examples when necessary.

            Student Question: {question}
            """
        )
        return response.text or "No answer generated."

    except Exception as error:
        return f"AI Error: {error}"


def save_message(role, content):
    if "messages" not in st.session_state:
        st.session_state.messages = []

    st.session_state.messages.append({
        "role": role,
        "content": content
    })


def clear_chat():
    st.session_state.messages = []

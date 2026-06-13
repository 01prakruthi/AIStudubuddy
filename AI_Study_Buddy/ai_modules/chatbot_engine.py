import google.generativeai as genai
from flask import current_app

def chat_with_notes(user_message: str, note_text: str, history: list) -> str:
    """
    Chat with Gemini about uploaded study notes.
    """

    genai.configure(
        api_key=current_app.config['GOOGLE_API_KEY']
    )

    model = genai.GenerativeModel('gemini-2.0-flash')

    context = note_text[:30000] if note_text else "No study notes available."

    prompt = f"""
You are a helpful AI Study Buddy.

Study Notes:
{context}

Previous Conversation:
{history[-10:]}

Student Question:
{user_message}

Instructions:
- Answer based on the study notes whenever possible.
- Explain concepts clearly and simply.
- If the answer is not in the notes, mention that and provide general knowledge.
- Keep answers concise and student-friendly.
"""

    response = model.generate_content(prompt)

    return response.text


def general_chat(user_message: str, history: list) -> str:
    """
    General Gemini chat.
    """

    genai.configure(
        api_key=current_app.config['GOOGLE_API_KEY']
    )

    model = genai.GenerativeModel('gemini-2.0-flash')

    prompt = f"""
Conversation History:
{history[-10:]}

User:
{user_message}
"""

    response = model.generate_content(prompt)

    return response.text
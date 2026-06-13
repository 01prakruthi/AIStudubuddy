import google.generativeai as genai
import json
import re
from flask import current_app

def generate_quiz(text: str, num_questions: int = 5) -> list:

    genai.configure(
        api_key=current_app.config['GOOGLE_API_KEY']
    )

    model = genai.GenerativeModel('gemini-2.0-flash')

    max_chars = 40000
    if len(text) > max_chars:
        text = text[:max_chars]

    prompt = f"""
Generate exactly {num_questions} multiple-choice questions.

Return ONLY valid JSON.

Format:
[
  {{
    "question": "Question text?",
    "option_a": "Option A",
    "option_b": "Option B",
    "option_c": "Option C",
    "option_d": "Option D",
    "correct_answer": "A",
    "explanation": "Explanation"
  }}
]

Study Material:
{text}
"""

    response = model.generate_content(prompt)

    response_text = response.text.strip()

    response_text = re.sub(r'^```json\\s*', '', response_text)
    response_text = re.sub(r'\\s*```$', '', response_text)

    return json.loads(response_text)
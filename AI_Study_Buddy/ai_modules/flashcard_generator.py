import google.generativeai as genai
import json
import re
from flask import current_app

def generate_flashcards(text: str, num_cards: int = 10) -> list:

    print("Google Key:", current_app.config.get("GOOGLE_API_KEY"))

    genai.configure(
        api_key=current_app.config['GOOGLE_API_KEY']
    )

    model = genai.GenerativeModel('gemini-2.0-flash')

    max_chars = 40000
    if len(text) > max_chars:
        text = text[:max_chars]

    prompt = f"""
Generate exactly {num_cards} study flashcards.

Return ONLY valid JSON.

Format:
[
  {{
    "front": "Question or Concept",
    "back": "Answer or Explanation"
  }}
]

Study Material:
{text}
"""

    response = model.generate_content(prompt)

    response_text = response.text.strip()

    response_text = re.sub(r'^```json\s*', '', response_text)
    response_text = re.sub(r'\s*```$', '', response_text)

    return json.loads(response_text)
import google.generativeai as genai
from flask import current_app

def summarize_text(text: str) -> str:
    """
    Generate a structured summary of study notes using Gemini.
    """

    genai.configure(
        api_key=current_app.config['GOOGLE_API_KEY']
    )

    model = genai.GenerativeModel('gemini-2.0-flash')

    # Truncate very long texts
    max_chars = 50000
    if len(text) > max_chars:
        text = text[:max_chars] + "\n\n[Text truncated for processing...]"

    prompt = f"""
You are an expert study assistant.

Analyze the following study notes and create a comprehensive, well-structured summary.

Structure your summary with:

1. Overview
   - A brief 2-3 sentence overview of the main topic

2. Key Concepts
   - The most important concepts explained clearly

3. Main Points
   - Bullet points of critical information to remember

4. Important Details
   - Any formulas, dates, definitions, or specific facts

5. Study Tips
   - 2-3 tips for remembering this material

Study Notes:
{text}

Provide a clear, student-friendly summary that helps with exam preparation.
"""

    response = model.generate_content(prompt)

    return response.text
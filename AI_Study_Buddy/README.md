# AI Study Buddy

An AI-powered study assistant built with Flask and Claude. Upload your PDF notes and get:
- Smart AI summaries
- Auto-generated multiple-choice quizzes
- Flashcard sets
- An AI tutor that knows your material

## Quick Start

```bash
# 1. Clone / download the project

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # Mac/Linux
venv\\Scripts\\activate        # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# 5. Run the app
python app.py
# Open http://127.0.0.1:5000
```

## Project Structure

| Folder | Purpose |
|--------|---------|
| `routes/` | Flask blueprints (auth, upload, summary, quiz, flashcard, chatbot) |
| `models/` | SQLAlchemy database models |
| `ai_modules/` | Claude API integrations |
| `templates/` | Jinja2 HTML templates |
| `static/` | CSS, JS, images |
| `uploads/` | User PDFs and extracted text |
| `database/` | SQLite database |

## Getting an Anthropic API Key

1. Sign up at https://console.anthropic.com
2. Create an API key
3. Add it to your `.env` file

## Features

- **Upload**: PDF files up to 16MB
- **Summarize**: Structured study summaries with key concepts and tips
- **Quiz**: 3-10 multiple-choice questions with explanations
- **Flashcards**: 5-20 flip-card study sets
- **Chat**: Conversational AI tutor scoped to your notes

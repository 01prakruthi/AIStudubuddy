from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app import db
from models.notes import Note
from models.quiz import Quiz, QuizQuestion
from ai_modules.pdf_reader import load_extracted_text
from ai_modules.quiz_generator import generate_quiz

quiz = Blueprint('quiz', __name__)

@quiz.route('/notes/<int:note_id>/quiz')
@login_required
def start_quiz(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    num_questions = int(request.args.get('num', 5))
    num_questions = max(3, min(10, num_questions))
    try:
        text = load_extracted_text(note.extracted_text_path)
        questions_data = generate_quiz(text, num_questions)
        q = Quiz(note_id=note_id, user_id=current_user.id, total=len(questions_data))
        db.session.add(q)
        db.session.flush()
        for qd in questions_data:
            qq = QuizQuestion(
                quiz_id=q.id,
                question=qd['question'],
                option_a=qd['option_a'],
                option_b=qd['option_b'],
                option_c=qd['option_c'],
                option_d=qd['option_d'],
                correct_answer=qd['correct_answer'].upper(),
                explanation=qd.get('explanation', '')
            )
            db.session.add(qq)
        db.session.commit()
        return render_template('quiz.html', note=note, quiz=q, questions=q.questions)
    except Exception as e:
        flash(f'Error generating quiz: {str(e)}', 'danger')
        return redirect(url_for('upload.dashboard'))

@quiz.route('/quiz/<int:quiz_id>/submit', methods=['POST'])
@login_required
def submit_quiz(quiz_id):
    q = Quiz.query.filter_by(id=quiz_id, user_id=current_user.id).first_or_404()
    score = 0
    results = []
    for question in q.questions:
        answer = request.form.get(f'q_{question.id}', '').upper()
        correct = answer == question.correct_answer.upper()
        if correct:
            score += 1
        results.append({
            'question': question,
            'user_answer': answer,
            'correct': correct
        })
    q.score = score
    db.session.commit()
    return render_template('quiz.html', note=q.note, quiz=q, questions=q.questions,
                           submitted=True, results=results, score=score)

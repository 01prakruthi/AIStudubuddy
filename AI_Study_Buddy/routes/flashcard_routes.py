from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from models.notes import Note
from models.flashcard import Flashcard
from ai_modules.pdf_reader import load_extracted_text
from ai_modules.flashcard_generator import generate_flashcards

flashcard = Blueprint('flashcard', __name__)

@flashcard.route('/notes/<int:note_id>/flashcards')
@login_required
def view_flashcards(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    cards = Flashcard.query.filter_by(note_id=note_id, user_id=current_user.id).all()
    if not cards:
        return redirect(url_for('flashcard.generate', note_id=note_id))
    return render_template('flashcards.html', note=note, flashcards=cards)

@flashcard.route('/notes/<int:note_id>/flashcards/generate')
@login_required
def generate(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    num_cards = int(request.args.get('num', 10))
    num_cards = max(5, min(20, num_cards))
    # Delete existing
    Flashcard.query.filter_by(note_id=note_id, user_id=current_user.id).delete()
    db.session.commit()
    try:
        text = load_extracted_text(note.extracted_text_path)
        cards_data = generate_flashcards(text, num_cards)
        for cd in cards_data:
            fc = Flashcard(note_id=note_id, user_id=current_user.id,
                           front=cd['front'], back=cd['back'])
            db.session.add(fc)
        db.session.commit()
        flash(f'{len(cards_data)} flashcards generated!', 'success')
        return redirect(url_for('flashcard.view_flashcards', note_id=note_id))
    except Exception as e:
        flash(f'Error generating flashcards: {str(e)}', 'danger')
        return redirect(url_for('upload.dashboard'))

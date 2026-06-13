from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from models.notes import Note, Summary
from ai_modules.pdf_reader import load_extracted_text
from ai_modules.summarizer import summarize_text

summary = Blueprint('summary', __name__)

@summary.route('/notes/<int:note_id>/summarize')
@login_required
def generate_summary(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    existing = Summary.query.filter_by(note_id=note_id).first()
    if existing:
        return render_template('summary.html', note=note, summary=existing)
    try:
        text = load_extracted_text(note.extracted_text_path)
        content = summarize_text(text)
        s = Summary(note_id=note_id, content=content)
        db.session.add(s)
        db.session.commit()
        flash('Summary generated!', 'success')
        return render_template('summary.html', note=note, summary=s)
    except Exception as e:
        flash(f'Error generating summary: {str(e)}', 'danger')
        return redirect(url_for('upload.dashboard'))

@summary.route('/notes/<int:note_id>/summary/regenerate', methods=['POST'])
@login_required
def regenerate_summary(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    existing = Summary.query.filter_by(note_id=note_id).first()
    if existing:
        db.session.delete(existing)
        db.session.commit()
    return redirect(url_for('summary.generate_summary', note_id=note_id))

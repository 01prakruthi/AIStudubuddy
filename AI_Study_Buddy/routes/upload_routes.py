import os
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from models.notes import Note
from ai_modules.pdf_reader import extract_text_from_pdf, save_extracted_text

upload = Blueprint('upload', __name__)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@upload.route('/dashboard')
@login_required
def dashboard():
    notes = Note.query.filter_by(user_id=current_user.id).order_by(Note.uploaded_at.desc()).all()
    from models.quiz import Quiz
    from models.flashcard import Flashcard
    quizzes_count = Quiz.query.filter_by(user_id=current_user.id).count()
    flashcards_count = Flashcard.query.filter_by(user_id=current_user.id).count()
    return render_template('dashboard.html', notes=notes,
                           quizzes_count=quizzes_count, flashcards_count=flashcards_count)

@upload.route('/upload', methods=['GET', 'POST'])
@login_required
def upload_notes():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        file = request.files.get('pdf_file')

        if not title:
            flash('Please provide a title for your notes.', 'danger')
            return render_template('upload_notes.html')
        if not file or file.filename == '':
            flash('Please select a PDF file.', 'danger')
            return render_template('upload_notes.html')
        if not allowed_file(file.filename):
            flash('Only PDF files are allowed.', 'danger')
            return render_template('upload_notes.html')

        filename = secure_filename(f"{current_user.id}_{file.filename}")
        pdf_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(pdf_path)

        try:
            text = extract_text_from_pdf(pdf_path)
            text_filename = filename.replace('.pdf', '.txt')
            text_path = os.path.join(current_app.config['EXTRACTED_TEXT_FOLDER'], text_filename)
            save_extracted_text(text, text_path)
        except Exception as e:
            flash(f'Error extracting text from PDF: {str(e)}', 'danger')
            return render_template('upload_notes.html')

        note = Note(user_id=current_user.id, title=title,
                    filename=filename, extracted_text_path=text_path)
        db.session.add(note)
        db.session.commit()
        flash(f'Notes "{title}" uploaded successfully!', 'success')
        return redirect(url_for('upload.dashboard'))
    return render_template('upload_notes.html')

@upload.route('/notes/<int:note_id>/delete', methods=['POST'])
@login_required
def delete_note(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    # Delete files
    for path in [os.path.join(current_app.config['UPLOAD_FOLDER'], note.filename),
                 note.extracted_text_path]:
        if path and os.path.exists(path):
            os.remove(path)
    db.session.delete(note)
    db.session.commit()
    flash('Notes deleted.', 'info')
    return redirect(url_for('upload.dashboard'))

from app import db
from datetime import datetime

class Note(db.Model):
    __tablename__ = 'notes'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    filename = db.Column(db.String(200), nullable=False)
    extracted_text_path = db.Column(db.String(300))
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

    summaries = db.relationship('Summary', backref='note', lazy=True, cascade='all, delete-orphan')
    quizzes = db.relationship('Quiz', backref='note', lazy=True, cascade='all, delete-orphan')
    flashcards = db.relationship('Flashcard', backref='note', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Note {self.title}>'

class Summary(db.Model):
    __tablename__ = 'summaries'
    id = db.Column(db.Integer, primary_key=True)
    note_id = db.Column(db.Integer, db.ForeignKey('notes.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

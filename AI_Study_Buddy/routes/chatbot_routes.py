from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app import db
from models.notes import Note
from models.flashcard import ChatHistory
from ai_modules.pdf_reader import load_extracted_text
from ai_modules.chatbot_engine import chat_with_notes, general_chat

chatbot = Blueprint('chatbot', __name__)

@chatbot.route('/chatbot')
@chatbot.route('/chatbot/<int:note_id>')
@login_required
def chat_page(note_id=None):
    note = None
    notes = Note.query.filter_by(user_id=current_user.id).all()
    if note_id:
        note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    history = []
    if note_id:
        rows = ChatHistory.query.filter_by(user_id=current_user.id, note_id=note_id)\
                                .order_by(ChatHistory.timestamp.asc()).limit(20).all()
    else:
        rows = ChatHistory.query.filter_by(user_id=current_user.id, note_id=None)\
                                .order_by(ChatHistory.timestamp.asc()).limit(20).all()
    for row in rows:
        history.append({'role': row.role, 'content': row.content})
    return render_template('chatbot.html', note=note, notes=notes, history=history)

@chatbot.route('/chatbot/send', methods=['POST'])
@login_required
def send_message():
    data = request.get_json()
    user_message = data.get('message', '').strip()
    note_id = data.get('note_id')

    if not user_message:
        return jsonify({'error': 'Empty message'}), 400

    history_rows = []
    if note_id:
        history_rows = ChatHistory.query.filter_by(user_id=current_user.id, note_id=note_id)\
                                        .order_by(ChatHistory.timestamp.asc()).limit(20).all()
    else:
        history_rows = ChatHistory.query.filter_by(user_id=current_user.id, note_id=None)\
                                        .order_by(ChatHistory.timestamp.asc()).limit(20).all()

    history = [{'role': r.role, 'content': r.content} for r in history_rows]

    try:
        if note_id:
            note = Note.query.filter_by(id=note_id, user_id=current_user.id).first()
            note_text = load_extracted_text(note.extracted_text_path) if note else ""
            reply = chat_with_notes(user_message, note_text, history)
        else:
            reply = general_chat(user_message, history)

        # Save to history
        user_msg = ChatHistory(user_id=current_user.id, note_id=note_id,
                               role='user', content=user_message)
        asst_msg = ChatHistory(user_id=current_user.id, note_id=note_id,
                               role='assistant', content=reply)
        db.session.add(user_msg)
        db.session.add(asst_msg)
        db.session.commit()
        return jsonify({'reply': reply})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot.route('/chatbot/clear', methods=['POST'])
@login_required
def clear_history():
    note_id = request.get_json().get('note_id')
    ChatHistory.query.filter_by(user_id=current_user.id, note_id=note_id).delete()
    db.session.commit()
    return jsonify({'status': 'cleared'})

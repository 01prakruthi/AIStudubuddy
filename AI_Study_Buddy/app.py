from flask import Flask
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_sqlalchemy import SQLAlchemy
from config import Config
import os

from extensions import db, bcrypt, login_manager
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['EXTRACTED_TEXT_FOLDER'], exist_ok=True)

    from routes.auth_routes import auth
    from routes.upload_routes import upload
    from routes.summary_routes import summary
    from routes.quiz_routes import quiz
    from routes.flashcard_routes import flashcard
    from routes.chatbot_routes import chatbot

    app.register_blueprint(auth)
    app.register_blueprint(upload)
    app.register_blueprint(summary)
    app.register_blueprint(quiz)
    app.register_blueprint(flashcard)
    app.register_blueprint(chatbot)
    from models.user import User

    with app.app_context():
        db.create_all()
    print("GOOGLE_API_KEY =", app.config.get("GOOGLE_API_KEY"))
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

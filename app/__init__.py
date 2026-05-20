from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import config, get_db_uri, get_upload_folder
import os
import sys
from pathlib import Path

db = SQLAlchemy()
login_manager = LoginManager()

def create_app(config_name='default'):
    app = Flask(__name__)

    if config_name == 'portable' and getattr(sys, 'frozen', False):
        meipass = sys._MEIPASS
        cfg = config[config_name]
        app.config['SECRET_KEY'] = cfg.SECRET_KEY
        app.config['SQLALCHEMY_DATABASE_URI'] = get_db_uri()
        app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
        app.config['UPLOAD_FOLDER'] = get_upload_folder()
        app.config['MAX_CONTENT_LENGTH'] = cfg.MAX_CONTENT_LENGTH
        app.config['ALLOWED_EXTENSIONS'] = cfg.ALLOWED_EXTENSIONS
        app.config['PASS_SALT'] = cfg.PASS_SALT
        app.config['DEBUG'] = False
        app.template_folder = os.path.join(meipass, 'app', 'templates')
        app.static_folder = os.path.join(meipass, 'app', 'static')
    else:
        app.config.from_object(config[config_name])

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    from app.routes.auth import bp as auth_bp
    from app.routes.content import bp as content_bp
    from app.routes.test import bp as test_bp
    from app.routes.admin import bp as admin_bp
    from app.routes.api import bp as api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(content_bp)
    app.register_blueprint(test_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)

    from app import models

    @login_manager.user_loader
    def load_user(user_id):
        return models.User.query.get(int(user_id))

    @app.context_processor
    def inject_sections():
        from app.models import Section
        return dict(get_sections=lambda: Section.query.order_by(Section.order_index).all())

    @app.route('/uploads/<path:filename>')
    def uploaded_file(filename):
        from flask import send_from_directory
        upload_folder = app.config.get('UPLOAD_FOLDER', 'app/uploads')
        return send_from_directory(upload_folder, filename)

    with app.app_context():
        db.create_all()

        if config_name == 'portable' and getattr(sys, 'frozen', False):
            from app.models import User
            if User.query.count() == 0:
                from demo_content.load_demo import load_demo_content
                load_demo_content(app)

    return app
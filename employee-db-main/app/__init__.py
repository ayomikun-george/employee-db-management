from flask import Flask
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect
from flask_login import LoginManager, UserMixin
from .database import db
from config import Config

csrf = CSRFProtect()


class AdminUser(UserMixin):
    id = "admin"


def create_app():
    app = Flask(__name__, template_folder='../templates')
    app.config.from_object(Config)
    db.init_app(app)
    Migrate(app, db)
    csrf.init_app(app)
    login_manager = LoginManager()
    login_manager.login_view = 'main.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        if user_id == "admin":
            return AdminUser()
        return None

    from app.api import api as api_blueprint
    csrf.exempt(api_blueprint)
    app.register_blueprint(api_blueprint)
    from app.routes import main as html_blueprint
    app.register_blueprint(html_blueprint)
    with app.app_context():
        from app import models  # noqa: F401
    return app

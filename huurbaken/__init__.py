from flask import Flask
from .extensions import db, csrf, limiter
from .blueprints.main import main_bp
from .blueprints.errors import errors_bp
from config import config_by_name

def create_app(config_name='development'):
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])
    db.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)
    app.register_blueprint(main_bp)
    app.register_blueprint(errors_bp)
    with app.app_context():
        db.create_all()
    return app

import os
from flask import Flask
from .extensions import db, csrf, limiter
from .blueprints.main import main_bp
from .blueprints.errors import errors_bp
from config import config_by_name

def create_app(config_name='development'):
    # Get the absolute path to the project root (one level up from this file)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Explicitly tell Flask where templates and static folders are
    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, 'templates'),
        static_folder=os.path.join(base_dir, 'static')
    )
    
    app.config.from_object(config_by_name[config_name])
    
    # Initialize extensions
    db.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)
    
    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(errors_bp)
    
    # Create database tables
    with app.app_context():
        db.create_all()
    

    
    return app
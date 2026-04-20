# backend/app/__init__.py
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    """Flask application factory with database"""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    
    # CORS - allows Chrome extension
    CORS(app, 
         origins=["chrome-extension://*", "http://localhost:*", "http://127.0.0.1:*"],
         supports_credentials=True)

    # Register blueprint
    from app.routes.scan_routes import scan_bp
    app.register_blueprint(scan_bp, url_prefix='/api')

    # Health check
    @app.route('/')
    def home():
        return {
            "message": "SecureBrowse Lite Backend is running with MySQL!",
            "endpoints": {
                "scan_url": "POST /api/scan-url",
                "scan_file": "POST /api/scan-file",
                "history": "GET /api/history"
            },
            "status": "healthy"
        }, 200

    # Create database tables on first run
    with app.app_context():
        db.create_all()

    return app
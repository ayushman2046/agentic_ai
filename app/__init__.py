from flask import Flask
from app.config import DevConfig
from app.main.models.database import Database
from app.main.routes.agent_routes import agent_bp

def create_app():
    app = Flask(__name__)

    app.config.from_object(DevConfig)
    app.register_blueprint(agent_bp)
    app.db = Database(app)
    return app
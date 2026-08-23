from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app)

    from app.routes.autenticacion import auth_bp
    from app.routes.paradoja import paradoja_bp
    from app.routes.debate import debate_bp
    from app.routes.ranking import ranking_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(paradoja_bp)
    app.register_blueprint(debate_bp)
    app.register_blueprint(ranking_bp)

    return app
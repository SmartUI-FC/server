from flask import Flask
from flask_cors import CORS

# Routes
from .routes import score_routes

app = Flask(__name__)
cors = CORS(app)

def init_app(config):
    # Configuration
    app.config.from_object(config)

    # Blueprints
    app.register_blueprint(score_routes.main, url_prefix='/')

    return app
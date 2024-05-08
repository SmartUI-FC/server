from flask import Flask

# Routes
from .routes import score_routes

app = Flask(__name__)

def init_app(config):
    # Configuration
    app.config.from_object(config)

    # Blueprints
    app.register_blueprint(score_routes.main, url_prefix='/')

    return app
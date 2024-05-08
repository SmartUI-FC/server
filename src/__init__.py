from flask import Flask

# Routes
from .routes import ScoreRoutes

app = Flask(__name__)

def init_app(config):
    # Configuration
    app.config.from_object(config)

    # Blueprints
    app.register_blueprint(ScoreRoutes.main, url_prefix='/')

    return app
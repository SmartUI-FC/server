from flask import Blueprint, jsonify, request
from src.utils.scorer import scorer

import traceback

main = Blueprint('score_blueprint', __name__)

@main.route('/')
def index():
    return "Home", 200

@main.route('/scoreUi', methods=['POST'])
def scoreUi():
    score = scorer.score("ui_scorer/logo.png")
    return (score.__dict__), 200

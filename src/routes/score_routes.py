from flask import Blueprint, jsonify, request
from src.utils.scorer import scorer
from src.models.ui_score import UiScore

main = Blueprint('score_blueprint', __name__)

@main.route('/')
def index():
    return "Home", 200

@main.route('/scoreUi', methods=['POST'])
def scoreUi():
    score_model = UiScore(scorer.score("ui_scorer/logo.png"))
    score_json = score_model.to_json()
    score_json.headers.add("Access-Control-Allow-Origin", "*")
    return score_json, 200
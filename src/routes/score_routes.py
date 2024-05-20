from flask import Blueprint, jsonify, request, send_file
from src.utils.scorer import scorer
from src.utils.image_handler import extract_image
from src.models.ui_score import UiScore
from flask_cors import cross_origin


main = Blueprint('score_blueprint', __name__)

@main.route('/')
@cross_origin()
def index():
    return "Home", 200

@main.route('/scoreUi', methods=['POST'])
@cross_origin()
def scoreUi():
    image = extract_image(request)
    score_model = UiScore(scorer.score("ui_scorer/logo.png"))
    # score_model = UiScore(scorer.score(image))
    score_json = score_model.to_json()
    if image is not None:
        score_json['image loaded'] = 'Yes'
    else:
        score_json['image loaded'] = 'No'
    return score_json, 200
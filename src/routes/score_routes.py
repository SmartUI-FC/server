from flask import Blueprint, jsonify, request, send_file
from src.utils.scorer import scorer
from src.utils.image_handler import extract_image
from src.models.ui_score import UiScore
from flask_cors import cross_origin
import os


main = Blueprint('score_blueprint', __name__)

@main.route('/')
@cross_origin()
def index():
    return "Home", 200

@main.route('/scoreUi', methods=['POST'])
@cross_origin()
def scoreUi():
    # Save image to tempfiles
    image_path = extract_image(request)

    if not image_path:
        error_msg = {'error': 'Not able to process image'}
        return jsonify(error_msg), 400
    
    score_model = UiScore(scorer.score(image_path))
    
    score_json = score_model.to_json()
    if image_path is not None:
        score_json['image loaded'] = 'Yes'
    else:
        score_json['image loaded'] = 'No'
    
    # Cleaning image from memory
    os.remove(image_path)
    
    return score_json, 200
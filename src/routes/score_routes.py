from flask import Blueprint, jsonify, request

import traceback

main = Blueprint('score_blueprint', __name__)

@main.route('/')
def index():
    return "Home", 200

from ui_scorer import UIScorer
from dotenv import load_dotenv
from os import getenv

# Init ui_scorer
api_keys = {"visual_alignment": getenv("VISUAL_ALIGNMENT_KEY")}
scorer = UIScorer(api_keys)
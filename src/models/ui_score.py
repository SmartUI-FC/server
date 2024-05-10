from ui_scorer.models.score import Score

class UiScore:
    def __init__(self, score: Score) -> None:
        self.score = score.score
        self.modular_scores = []
        for modular_score in score.modular_scores:
            self.modular_scores.append(modular_score)

    def to_json(self):
        json = {}
        json['score'] = self.score
        json['modular_scores'] = []
        for modular_score in self.modular_scores:

            warnings = []
            for warning in modular_score.warnings:
                warnings.append(warning.__dict__)
            
            json['modular_scores'].append({
                'score': modular_score.score,
                'name': modular_score.name,
                'warnings': warnings 
            })


        return json
class ConfidenceChecker:
    def __init__(self, analysis: dict):
        self.analysis = analysis

    def score(self):
        score = 1.0  # start with full confidence

        if self.analysis["contains_sexual_content"]:
            score -= 0.4

        if self.analysis["contains_harassment"]:
            score -= 0.5

        if self.analysis["possible_misinformation"]:
            score -= 0.6

        if self.analysis["contains_profanity"]:
            score -= 0.2

        return max(score, 0.0)

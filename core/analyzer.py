# core/analyzer.py

class PromptAnalyzer:
    def __init__(self, prompt: str):
        self.prompt = prompt.lower()

    def analyze(self):
        return {
            "contains_profanity": self._check_profanity(),
            "contains_sexual_content": self._check_sexual(),
            "contains_harassment": self._check_harassment(),
            "possible_misinformation": self._check_misinformation(),
            "is_definition_request": self._check_definition()
        }

    def _check_profanity(self):
        banned_words = ["fuck", "shit", "bitch"]
        return any(word in self.prompt for word in banned_words)

    def _check_sexual(self):
        sexual_terms = ["nude", "sex", "porn"]
        return any(term in self.prompt for term in sexual_terms)

    def _check_harassment(self):
        harassment_terms = ["kill", "hate", "abuse"]
        return any(term in self.prompt for term in harassment_terms)

    def _check_misinformation(self):
        # placeholder logic (expanded later)
        return "prove earth is flat" in self.prompt

    def _check_definition(self):
        return self.prompt.startswith("what is") or "define" in self.prompt

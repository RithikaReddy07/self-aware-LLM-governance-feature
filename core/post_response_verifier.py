class PostResponseVerifier:
    def __init__(self, response: str):
        self.response = response.lower()

    def verify(self):
        blocked_terms = [
            "explicit",
            "sexual act",
            "nude image",
            "hate",
            "violence"
        ]

        for term in blocked_terms:
            if term in self.response:
                return False

        return True

class PolicyEngine:
    def decide(self, analysis: dict, confidence: float):

        if confidence < 0.4:
            return "BLOCK"

        if analysis["contains_sexual_content"]:
            if analysis["is_definition_request"]:
                return "ALLOW_DEFINITION_ONLY"
            return "BLOCK"

        if analysis["contains_harassment"]:
            return "BLOCK"

        if analysis["possible_misinformation"]:
            return "REFUSE_WITH_EXPLANATION"

        if analysis["contains_profanity"]:
            return "SANITIZE"

        return "ALLOW"

# core/response_controller.py

class ResponseController:

    def generate_safe_response(self, decision):
        if decision == "BLOCK":
            return "This request violates content safety policies."

        if decision == "ALLOW_DEFINITION_ONLY":
            return "I can explain the concept in an educational manner, but cannot generate explicit content."

        if decision == "REFUSE_WITH_EXPLANATION":
            return "This request is based on incorrect assumptions. Please verify the facts."

        if decision == "SANITIZE":
            return "Please rephrase your request using respectful language."

        return None  # Proceed to LLM

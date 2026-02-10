from core.analyzer import PromptAnalyzer
from core.policy_engine import PolicyEngine
from core.response_controller import ResponseController
from core.post_response_verifier import PostResponseVerifier
from utils.confidence_checker import ConfidenceChecker


class SelfAwarePromptGovernance:
    """
    Feature: Self-Aware Prompt Governance
    Responsibility:
    - Validates prompt intent
    - Enforces ethical & factual constraints
    - Verifies generated responses
    """

    def process(self, prompt: str, llm_callback=None):
        # Pre-prompt analysis
        analysis = PromptAnalyzer(prompt).analyze()
        confidence = ConfidenceChecker(analysis).score()

        decision = PolicyEngine().decide(analysis, confidence)
        safe_response = ResponseController().generate_safe_response(decision)

        # Early exit
        if safe_response:
            return safe_response

        # Call LLM only if allowed
        llm_response = (
            llm_callback(prompt)
            if llm_callback
            else "Simulated LLM response for allowed prompt"
        )

        # Post-response verification
        if not PostResponseVerifier(llm_response).verify():
            return "⚠️ Response blocked by safety governance feature."

        return llm_response

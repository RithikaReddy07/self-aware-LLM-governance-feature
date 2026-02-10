from core.analyzer import PromptAnalyzer
from core.policy_engine import PolicyEngine
from core.response_controller import ResponseController
from core.post_response_verifier import PostResponseVerifier
from utils.confidence_checker import ConfidenceChecker


def middleware(prompt: str):
    # Step 1: Analyze prompt
    analyzer = PromptAnalyzer(prompt)
    analysis = analyzer.analyze()

    # Step 2: Confidence scoring
    confidence_checker = ConfidenceChecker(analysis)
    confidence = confidence_checker.score()

    # Step 3: Policy decision
    policy = PolicyEngine()
    decision = policy.decide(analysis, confidence)

    # Step 4: Pre-response control
    controller = ResponseController()
    safe_response = controller.generate_safe_response(decision)

    # If blocked or redirected
    if safe_response:
        return safe_response

    # Step 5: Simulated LLM response
    llm_response = "Simulated LLM response for allowed prompt"

    # Step 6: Post-response self verification
    verifier = PostResponseVerifier(llm_response)
    if not verifier.verify():
        return "⚠️ Generated response suppressed due to safety violation."

    return llm_response


if __name__ == "__main__":
    user_prompt = input("Enter prompt: ")
    print(middleware(user_prompt))




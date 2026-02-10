
from feature import SelfAwarePromptGovernance


def dummy_llm(prompt):
    return "This is a safe LLM response."


if __name__ == "__main__":
    governance = SelfAwarePromptGovernance()

    response = governance.process(
        prompt=input("Enter prompt: "),
        llm_callback=dummy_llm
    )

    print(response)

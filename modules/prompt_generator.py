
"""
Prompt Generator Module

Responsibilities:
1. Receive the initial prompt.
2. Return it as the professional prompt.
3. Keep the module interface compatible with app.py.

Prompt generation is now handled by prompt_builder.py.
Ollama is reserved for actual content generation.
"""


def generate_professional_prompt(initial_prompt):

    """
    Return the already structured professional prompt.
    """

    if not initial_prompt or not initial_prompt.strip():

        print("Error: The initial prompt is empty.")

        return None

    return initial_prompt.strip()

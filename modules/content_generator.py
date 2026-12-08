
"""
Content Generator Module

Responsibilities:
1. Receive the approved professional prompt.
2. Send the prompt to Ollama.
3. Generate the requested content.
4. Return the final content.
"""

import ollama

from config.settings import MODEL_NAME


def generate_content(approved_prompt):
    """
    Generate final content using the approved prompt.

    Args:
        approved_prompt (str): Prompt approved by the user.

    Returns:
        str: Generated content, or None if generation fails.
    """

    system_instruction = """
You are an expert professional content writer.

Your responsibility is to generate high-quality content
according to the instructions provided by the user.

IMPORTANT WRITING RULES:

1. Follow the approved prompt carefully.
2. Respect the requested topic and target audience.
3. Maintain the specified tone and writing style.
4. Follow the requested content structure.
5. Use headings and subheadings where appropriate.
6. Incorporate SEO keywords naturally.
7. Provide useful explanations and relevant examples.
8. Avoid unnecessary repetition and filler.
9. Maintain logical flow between sections.
10. Aim for the requested word count.

Do not ignore the user's instructions.

Return the final content only.
Do not explain your writing process.
"""

    try:

        print("\nGenerating your content... Please wait.\n")

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_instruction
                },
                {
                    "role": "user",
                    "content": approved_prompt
                }
            ]
        )

        generated_content = response["message"]["content"].strip()

        if not generated_content:

            raise ValueError("Ollama returned empty content.")

        return generated_content

    except Exception as error:

        print(f"Error generating content: {error}")

        return None


if __name__ == "__main__":

    sample_approved_prompt = """
    ROLE:
    You are an expert healthcare technology writer.

    TOPIC:
    Artificial Intelligence in Healthcare.

    TARGET AUDIENCE:
    Beginners.

    CONTENT TYPE:
    Blog article.

    TONE:
    Professional and informative.

    WORD COUNT:
    Approximately 500 words.

    KEYWORDS:
    AI, healthcare, medical technology.

    INSTRUCTIONS:
    Write a detailed and engaging article explaining how
    artificial intelligence is used in healthcare.

    Include:
    - An engaging introduction.
    - Practical applications of AI in healthcare.
    - Examples of how AI helps healthcare professionals.
    - Benefits and challenges.
    - A clear conclusion.

    Use headings and subheadings.
    Explain technical concepts in simple language.
    Avoid unnecessary repetition.
    """

    final_content = generate_content(sample_approved_prompt)

    if final_content:

        print("\n========== GENERATED CONTENT ==========\n")

        print(final_content)

        print("\n========== CONTENT GENERATION COMPLETE ==========")

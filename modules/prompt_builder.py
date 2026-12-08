
"""
Prompt Builder Module

Responsibilities:
1. Receive structured user requirements.
2. Convert requirements into a professional prompt.
3. Return the generated prompt as a string.
"""


def build_prompt(requirements):

    prompt = f"""
You are an expert professional content writer.

Create content using the following requirements:

TOPIC:
{requirements['topic']}

TARGET AUDIENCE:
{requirements['target_audience']}

CONTENT TYPE:
{requirements['content_type']}

TONE:
{requirements['tone']}

DESIRED WORD COUNT:
Approximately {requirements['word_count']} words.

SEO KEYWORDS:
{requirements['keywords']}

ADDITIONAL INSTRUCTIONS:
{requirements['additional_instructions']}

CONTENT REQUIREMENTS:

1. Stay focused on the given topic.
2. Write specifically for the target audience.
3. Maintain the requested tone throughout.
4. Use a clear and logical structure.
5. Include relevant headings and subheadings.
6. Naturally incorporate the provided keywords.
7. Follow the additional instructions.
8. Avoid unnecessary repetition.
9. Make the content informative and engaging.
"""

    return prompt.strip()


if __name__ == "__main__":

    sample_requirements = {
        "topic": "Artificial Intelligence in Healthcare",
        "target_audience": "Beginners",
        "content_type": "Blog article",
        "tone": "Professional and informative",
        "word_count": 1500,
        "keywords": "AI, healthcare, medical technology",
        "additional_instructions": "Include real-world examples"
    }

    generated_prompt = build_prompt(sample_requirements)

    print("\n========== GENERATED PROMPT ==========\n")
    print(generated_prompt)
    print("\n========== PROMPT BUILDING COMPLETE ==========")

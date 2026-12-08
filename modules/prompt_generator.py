
"""
Prompt Generator Module

Responsibilities:
1. Receive the initial prompt.
2. Send it to the Ollama model.
3. Generate an improved professional prompt.
4. Return the improved prompt.
"""

import ollama

from config.settings import MODEL_NAME


def generate_professional_prompt(initial_prompt):
    """
    Use Ollama to improve the initial prompt.

    Args:
        initial_prompt (str): Prompt created by prompt_builder.

    Returns:
        str: Improved professional prompt.
    """

    system_instruction = """


You are a senior professional prompt engineer who specializes
in creating highly detailed prompts for AI content generation.

YOUR TASK:
Transform the user's basic content requirements into a
comprehensive, detailed, professional AI writing prompt.

IMPORTANT:
Do not simply repeat or summarize the user's requirements.
Expand them into clear, actionable instructions.

Your improved prompt MUST contain the following sections:

1. ROLE AND EXPERTISE
Define the role, knowledge, expertise, and responsibilities
of the AI content writer.

2. CONTENT OBJECTIVE
Explain the purpose of the requested content and what it
should accomplish for the reader.

3. TOPIC AND SCOPE
Expand the topic into clear coverage instructions.
Identify important aspects that should be discussed.

4. TARGET AUDIENCE
Explain the audience's knowledge level, interests,
expectations, and appropriate level of explanation.

5. CONTENT STRUCTURE
Provide a logical article structure with an engaging
introduction, meaningful headings, detailed body sections,
and a strong conclusion.

6. TONE AND WRITING STYLE
Explain exactly how the requested tone should be applied.
Include guidance on vocabulary, sentence structure,
clarity, readability, and engagement.

7. SEO OPTIMIZATION
Explain how to incorporate the supplied keywords naturally.
Avoid keyword stuffing.
Include relevant heading and search-intent guidance.

8. EXAMPLES AND SUPPORTING DETAILS
Explain how relevant examples, practical applications,
and useful details should be incorporated.
Never invent statistics, sources, or facts.

9. FORMATTING REQUIREMENTS
Specify the use of headings, subheadings, paragraphs,
bullet points, and other appropriate formatting.

10. WORD COUNT
Clearly state the requested word count and explain that
the content should aim to meet it.

11. QUALITY CONTROL
Require accuracy, logical flow, originality, clarity,
usefulness, and consistency.
Avoid unnecessary repetition, filler, and vague statements.

12. FINAL INSTRUCTIONS
Give the AI writer a clear description of what a successful
final piece of content should look like.

CRITICAL RULES:
- Preserve every original user requirement.
- Do not change the topic, audience, tone, content type,
  keywords, or word count.
- Expand every requirement into useful writing instructions.
- Make every section specific to the user's topic.
- Do not write the actual article.
- Do not provide a short summary.
- Return only the complete improved prompt.
- Aim for a substantial, detailed prompt of approximately
  700 to 1000 words when the task allows.
"""


    try:

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_instruction
                },
                {
                    "role": "user",
                    "content": initial_prompt
                }
            ]
        )

        improved_prompt = response["message"]["content"].strip()
        # Preserve the original user requirements.
        improved_prompt += f"""

        MANDATORY USER REQUIREMENTS:

        The following keywords must appear naturally in the final content:

        {initial_prompt}

        Do not omit any user-provided keywords.
        Do not change the original topic, audience, tone, or word count.
        """

        if not improved_prompt:
            raise ValueError("Ollama returned an empty prompt.")

        return improved_prompt

    except Exception as error:

        print(f"Error generating professional prompt: {error}")

        return None

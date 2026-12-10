
"""
Prompt Builder Module

Responsibilities:
1. Receive structured user requirements.
2. Build a detailed professional writing prompt.
3. Preserve all user-provided keywords and instructions.
4. Return a clean, structured prompt without AI-generated repetition.
"""


def build_prompt(requirements):

    """Build a professional prompt using Python."""

    keywords = [
        keyword.strip()
        for keyword in requirements["keywords"].split(",")
        if keyword.strip()
    ]

    # Remove duplicate keywords while preserving their order.
    keywords = list(dict.fromkeys(keywords))

    keyword_list = "\n".join(
        f"- {keyword}" for keyword in keywords
    )

    prompt = f"""
ROLE AND EXPERTISE

You are an expert professional content writer with
strong knowledge of the subject you are writing about.
Your responsibility is to create accurate, engaging,
well-structured content for the intended audience.

CONTENT OBJECTIVE

Create a high-quality piece of content that informs,
engages, and provides value to the reader or viewer.

TOPIC AND SCOPE

Main Topic: {requirements['topic']}

Stay focused on this topic. Cover its important aspects
in sufficient detail. Maintain a logical progression
throughout the content.

TARGET AUDIENCE

Audience: {requirements['target_audience']}

Adapt the vocabulary, explanations, examples, and
level of detail to this audience.

CONTENT TYPE

Required Format: {requirements['content_type']}

Follow the conventions of this content format.

For example:
- Blog articles should use headings and paragraphs.
- YouTube scripts should sound natural when spoken.
- Social media posts should be concise and engaging.
- Reports should use a formal and organized structure.

TONE AND WRITING STYLE

Required Tone: {requirements['tone']}

Maintain this tone consistently. Use clear language,
appropriate vocabulary, and engaging explanations.

CONTENT STRUCTURE

Organize the content with:

1. An engaging introduction.
2. Clearly organized main sections.
3. Detailed explanations of important points.
4. Relevant examples where appropriate.
5. A meaningful conclusion.

SEO KEYWORDS

Include the following keywords naturally:

{keyword_list}

Use each keyword where relevant. Avoid keyword stuffing
and unnecessary repetition. Do not omit any keyword.

WORD COUNT

Target Word Count: Approximately {requirements['word_count']} words.

Aim to meet the requested word count without adding
unnecessary filler.

ADDITIONAL INSTRUCTIONS

{requirements['additional_instructions'] or "No additional instructions provided."}

QUALITY REQUIREMENTS

- Maintain relevance to the topic.
- Use clear and logical explanations.
- Avoid unnecessary repetition.
- Maintain consistency in tone and style.
- Use appropriate formatting.
- Do not invent statistics, quotations, or sources.
- Make the final content useful and engaging.

FINAL INSTRUCTION

Produce the requested {requirements['content_type']} about
{requirements['topic']} for {requirements['target_audience']}.

Follow all requirements above carefully.
Return only the completed content.
"""

    return prompt.strip()


# Test this module independently.
if __name__ == "__main__":

    sample_requirements = {
        "topic": "Human Evolution",
        "target_audience": "Research Students",
        "content_type": "YouTube Script",
        "tone": "Informative and Pun Intended",
        "word_count": 1500,
        "keywords": "man, apes, evolution, human",
        "additional_instructions": "Include interesting examples."
    }

    generated_prompt = build_prompt(sample_requirements)

    print("\n========== PROFESSIONAL PROMPT ==========\n")
    print(generated_prompt)

    print("\n========== PROMPT BUILDING COMPLETE ==========")

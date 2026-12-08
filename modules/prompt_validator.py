
"""
Prompt Validator Module

Checks whether the improved prompt contains the
essential user requirements.
"""

import re


def normalize_text(text):
    """Normalize text for flexible comparison."""
    text = str(text).lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def validate_prompt(prompt, requirements):

    if not prompt or not prompt.strip():
        return {
            "valid": False,
            "missing_requirements": ["Generated prompt is empty."]
        }

    normalized_prompt = normalize_text(prompt)
    missing_requirements = []

    # Check topic using its meaningful words.
    topic_words = normalize_text(
        requirements["topic"]
    ).split()

    if topic_words:
        found_words = sum(
            1 for word in topic_words
            if word in normalized_prompt.split()
        )

        # At least 70% of the topic words must appear.
        if found_words / len(topic_words) < 0.7:
            missing_requirements.append("topic")

    # Check target audience and tone.
    fields = {
        "target audience": requirements["target_audience"],
        "tone": requirements["tone"]
    }

    for field, value in fields.items():

        words = normalize_text(value).split()

        if words and not any(
            word in normalized_prompt.split()
            for word in words
        ):
            missing_requirements.append(field)

    # Check word count.
    word_count = str(requirements["word_count"])

    if word_count not in normalized_prompt.split():
        missing_requirements.append("word count")

    # Check keywords individually.
    keywords = requirements["keywords"].split(",")

    for keyword in keywords:

        keyword = normalize_text(keyword)

        if keyword and keyword not in normalized_prompt:
            missing_requirements.append(
                f"keyword: {keyword}"
            )

    return {
        "valid": len(missing_requirements) == 0,
        "missing_requirements": missing_requirements
    }


if __name__ == "__main__":

    sample_requirements = {
        "topic": "Avengers Doomsday",
        "target_audience": "Marvel Fans",
        "content_type": "Blog article",
        "tone": "Sarcastic",
        "word_count": 500,
        "keywords": "Doom, Iron Man, Loki",
        "additional_instructions": ""
    }

    sample_prompt = """
    Write a 500-word sarcastic blog article
    about Avengers: Doomsday for Marvel fans.
    Include Doom, Iron Man and Loki.
    """

    result = validate_prompt(
        sample_prompt,
        sample_requirements
    )

    print(result)

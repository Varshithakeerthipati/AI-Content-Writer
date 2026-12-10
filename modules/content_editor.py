
"""
Content Editor Module

Uses Gemini online and Ollama locally
to revise generated content.
"""

import streamlit as st
from modules.gemini_client import generate_with_gemini
from config.settings import MODEL_NAME
from modules.gemini_client import (
    generate_with_gemini,
    get_gemini_api_key
)


def edit_content(existing_content, edit_instruction):

    print("\nEditing content... Please wait.\n")

    prompt = f"""
You are a professional content editor.

Revise the following content according to the instructions.

EXISTING CONTENT:
{existing_content}

EDITING INSTRUCTIONS:
{edit_instruction}

Return the complete revised content.
Do not explain the changes.
"""

    try:
        try:
            api_key = get_gemini_api_key()
        except Exception:
            api_key = None

        if api_key:
            revised_content = generate_with_gemini(prompt)

        else:
            import ollama

            response = ollama.chat(
                model=MODEL_NAME,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            revised_content = response["message"]["content"]

        return revised_content if revised_content else None

    except Exception as error:
        print(f"Content editing error: {error}")
        return None

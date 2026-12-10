
"""
Content Generator Module

Uses Gemini for online deployment
and Ollama for local development.
"""

import streamlit as st
from modules.gemini_client import generate_with_gemini
from config.settings import MODEL_NAME
from modules.gemini_client import (
    generate_with_gemini,
    get_gemini_api_key
)


def generate_content(approved_prompt):

    print("\nGenerating content... Please wait.\n")

    try:
        # Use Gemini when an API key is configured.
        if get_gemini_api_key():
            result = generate_with_gemini(approved_prompt)

        else:
            # Otherwise, use local Ollama.
            import ollama

            response = ollama.chat(
                model=MODEL_NAME,
                messages=[
                    {
                        "role": "user",
                        "content": approved_prompt
                    }
                ]
            )

            result = response["message"]["content"]

        if result:
            return result

        return None

    except Exception as error:
        st.error(f"Gemini/Ollama error: {error}")
        return None

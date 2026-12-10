
import streamlit as st
from google import genai


def get_gemini_api_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


def generate_with_gemini(prompt):

    api_key = get_gemini_api_key()

    if not api_key:
        raise ValueError("Gemini API key not found.")

    client = genai.Client(api_key=api_key)

    # Try the primary model, then a lighter fallback.
    models = [
        "gemini-3.8-flash",
        "gemini-3.5-flash-lite"
    ]

    errors = []

    for model in models:

        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            if response.text:
                print(f"Content generated using {model}")
                return response.text

            errors.append(f"{model}: Empty response")

        except Exception as error:

            errors.append(f"{model}: {error}")
            print(f"{model} failed: {error}")

    raise RuntimeError(
        "All Gemini models failed:\n" + "\n".join(errors)
    )

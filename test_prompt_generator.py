
from modules.prompt_generator import generate_professional_prompt

initial_prompt = """
Write a blog article about Artificial Intelligence in Healthcare.

Target audience: Beginners
Tone: Professional and informative
Word count: 1500
Keywords: AI, healthcare, medical technology

Include real-world examples.
"""

print("\nSending prompt to Ollama... Please wait.\n")

result = generate_professional_prompt(initial_prompt)

if result:
    print("========== IMPROVED PROFESSIONAL PROMPT ==========")
    print(result)
    print("\n========== TEST SUCCESSFUL ==========")
else:
    print("Prompt generation failed. Check Ollama and try again.")

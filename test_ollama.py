
import ollama

MODEL_NAME = "qwen2.5:0.5b"


response = ollama.chat(
    model=MODEL_NAME,
    messages=[
        {
            "role": "system",
            "content": "You are a professional AI prompt engineer."
        },
        {
            "role": "user",
            "content": "Create a professional prompt for writing a blog about AI in healthcare."
        }
    ]
)

generated_text = response["message"]["content"]

print("\nGenerated Prompt:\n")
print(generated_text)

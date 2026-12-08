
from modules.project_storage import save_project
from modules.input_handler import collect_requirements
from modules.prompt_builder import build_prompt
from modules.prompt_generator import generate_professional_prompt
from modules.prompt_validator import validate_prompt
from modules.content_generator import generate_content


def main():

    print("\n========================================")
    print("          AI CONTENT WRITER")
    print("========================================")
  
    requirements = collect_requirements()

    print("\nBuilding your initial prompt")

    initial_prompt = build_prompt(requirements)

    print("\nImproving your prompt using Ollama")

    professional_prompt = generate_professional_prompt(
        initial_prompt
    )

    if not professional_prompt:
        print("Could not generate a professional prompt.")
        return

    print("\nValidating your professional prompt...")

    validation = validate_prompt(
        professional_prompt,
        requirements
    )

    if not validation["valid"]:

        print("\nYour prompt is missing some requirements:")

        for item in validation["missing_requirements"]:
            print(f"- {item}")

        print("\nPlease try generating the prompt again.")
        return

    print("\nPrompt validation successful!")

    while True:

        print("\n========== PROFESSIONAL PROMPT ==========\n")

        print(professional_prompt)

        print("\n========================================")

        print("\n1. Approve prompt and generate content")
        print("2. Edit prompt")
        print("3. Cancel")

        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            break

        elif choice == "2":

            print("\nEnter your revised prompt below.")
            print("When finished, type END on a new line.")

            edited_lines = []

            while True:

                line = input()

                if line.strip() == "END":
                    break

                edited_lines.append(line)

            edited_prompt = "\n".join(edited_lines).strip()

            if not edited_prompt:
                print("Prompt cannot be empty. Keeping previous prompt.")
                continue

            professional_prompt = edited_prompt

        elif choice == "3":

            print("\nContent generation cancelled.")
            return

        else:

            print("\nInvalid choice. Please try again.")

    print("\nGenerating your final content...")

    final_content = generate_content(professional_prompt)

    if not final_content:

        print("\nContent generation failed.")
        return

    print("\n========== FINAL CONTENT ==========\n")

    print(final_content)

    print("\nSaving your project...")

    save_project(
        requirements,
        initial_prompt,
        professional_prompt,
        final_content
    )
    print("\n========================================")
    print("       CONTENT GENERATION COMPLETE")
    print("========================================")


if __name__ == "__main__":

    main()

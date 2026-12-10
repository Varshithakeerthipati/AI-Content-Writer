
from modules.content_editor import edit_content
from modules.project_storage import save_project
from modules.input_handler import collect_requirements
from modules.prompt_builder import build_prompt
from modules.prompt_generator import generate_professional_prompt
from modules.content_generator import generate_content
from modules.project_manager import select_and_load_project


def show_main_menu():

    """Display the main application menu."""

    while True:

        print("\n===================================")
        print("          AI CONTENT WRITER")
        print("===================================")

        print("\n1. Create a new content project")
        print("2. View and load saved projects")
        print("3. Exit")

        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            return "new"

        elif choice == "2":
            return "saved"

        elif choice == "3":
            return "exit"

        else:
            print("\nInvalid choice. Please try again.")


def main():

    print("\n========================================")
    print("          NEW CONTENT PROJECT")
    print("========================================")

    # STEP 1: Collect user requirements

    requirements = collect_requirements()

    # STEP 2: Build initial prompt

    print("\nBuilding your initial prompt...")

    initial_prompt = build_prompt(requirements)

    # STEP 3: Generate professional prompt

    print("\nImproving your prompt using Ollama...")

    professional_prompt = generate_professional_prompt(
        initial_prompt
    )

    if not professional_prompt:
        print("\nCould not generate a professional prompt.")
        return

    # STEP 4: Confirm professional prompt creation
    print("\nProfessional prompt created successfully!")

    print("\nPrompt validation successful!")

    # STEP 5: Review and approve professional prompt

    while True:

        print("\n========== PROFESSIONAL PROMPT ==========\n")

        print(professional_prompt)

        print("\n========================================")

        print("\n1. Approve prompt and generate content")
        print("2. Edit entire professional prompt")
        print("3. Cancel")

        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            break

        elif choice == "2":

            print("\nYou are editing the complete professional prompt.")
            print("Enter your revised prompt.")
            print("Type END on a new line when finished.")

            edited_lines = []

            while True:

                line = input()

                if line.strip() == "END":
                    break

                edited_lines.append(line)

            edited_prompt = "\n".join(edited_lines).strip()

            if len(edited_prompt.split()) < 20:

                print("\nYour revised prompt is too short.")
                print("Please enter a complete professional prompt.")
                continue

            professional_prompt = edited_prompt

        elif choice == "3":

            print("\nContent generation cancelled.")
            return

        else:

            print("\nInvalid choice. Please try again.")

    # STEP 6: Generate final content

    print("\nGenerating your final content...")

    final_content = generate_content(professional_prompt)

    if not final_content:

        print("\nContent generation failed.")
        return

    # STEP 7: Review and edit generated content

    while True:

        print("\n========== GENERATED CONTENT ==========\n")

        print(final_content)

        print("\n========================================")

        print("\n1. Accept content and save project")
        print("2. Edit content")
        print("3. Cancel project")

        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            break

        elif choice == "2":

            edit_instruction = input(
                "\nHow would you like to improve the article? "
            ).strip()

            if not edit_instruction:

                print("\nEditing instruction cannot be empty.")
                continue

            revised_content = edit_content(
                final_content,
                edit_instruction
            )

            if revised_content:

                final_content = revised_content

                print("\nContent revised successfully!")

            else:

                print("\nEditing failed.")
                print("Your previous content has been preserved.")

        elif choice == "3":

            print("\nProject cancelled. Content was not saved.")
            return

        else:

            print("\nInvalid choice. Please try again.")

    # STEP 8: Save final approved project

    print("\nSaving your project...")

    saved_id = save_project(
        requirements,
        initial_prompt,
        professional_prompt,
        final_content
    )

    if saved_id:
        print("\nYour project has been saved successfully.")

    print("\n========================================")
    print("       CONTENT GENERATION COMPLETE")
    print("========================================")


if __name__ == "__main__":

    while True:

        choice = show_main_menu()

        if choice == "new":

            main()

        elif choice == "saved":

            loaded_project = select_and_load_project()

            if loaded_project:

                print("\nProject successfully retrieved!")

                print("\n========== SAVED CONTENT ==========\n")
                print(loaded_project["final_content"])

        elif choice == "exit":

            print("\nThank you for using AI Content Writer!")
            break

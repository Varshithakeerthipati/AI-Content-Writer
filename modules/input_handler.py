
"""
Input Handler Module

Responsibilities:
1. Collect content requirements from the user.
2. Validate user inputs.
3. Return requirements in a structured dictionary.
"""


def get_non_empty_input(message):
    

    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty. Please try again.")


def get_word_count():
   

    while True:
        value = input("Desired word count: ").strip()

        try:
            word_count = int(value)

            if 100 <= word_count <= 10000:
                return word_count

            print("Please enter a word count between 100 and 10000.")

        except ValueError:
            print("Please enter a valid whole number.")


def collect_requirements():
   

    print("\n===================================")
    print("       AI CONTENT WRITER    ")
    print("===================================\n")

    requirements = {
        "topic": get_non_empty_input("Enter your topic: "),

        "target_audience": get_non_empty_input(
            "Who is your target audience? "
        ),

        "content_type": get_non_empty_input(
            "What type of content do you need? "
        ),

        "tone": get_non_empty_input(
            "What tone should the content have? "
        ),

        "word_count": get_word_count(),

        "keywords": get_non_empty_input(
            "Enter keywords (comma-separated): "
        ),

        "additional_instructions": input(
            "Any additional instructions? (Optional): "
        ).strip()
    }

    return requirements


if __name__ == "__main__":

    user_requirements = collect_requirements()

    print("\n========== YOUR REQUIREMENTS ==========")

    for key, value in user_requirements.items():
        print(f"{key}: {value}")

    print("\nInput collection completed.")

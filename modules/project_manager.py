
"""
Project Manager Module

Responsibilities:
1. Display all saved projects.
2. Allow users to select a project.
3. Load and display saved project information.
"""

from modules.project_storage import list_projects, load_project


def display_saved_projects():

    """Display all previously saved projects."""

    projects = list_projects()

    print("\n===================================")
    print("         SAVED PROJECTS")
    print("===================================\n")

    if not projects:
        print("No saved projects found.")
        return

    for index, project in enumerate(projects, start=1):

        print(f"{index}. Topic: {project['topic']}")
        print(f"   Project ID: {project['project_id']}")
        print(f"   Created: {project['created_at']}")
        print("-----------------------------------")


def select_and_load_project():

    """Allow the user to select and load a saved project."""

    projects = list_projects()

    if not projects:
        print("\nNo saved projects available.")
        return None

    display_saved_projects()

    while True:

        choice = input(
            "\nEnter the project number to load (or 0 to cancel): "
        ).strip()

        if choice == "0":
            print("\nProject loading cancelled.")
            return None

        try:
            project_number = int(choice)

            if 1 <= project_number <= len(projects):
                selected_project = projects[project_number - 1]

                project = load_project(
                    selected_project["project_id"]
                )

                if project:
                    print("\nProject loaded successfully!")
                    return project

                return None

            print("Please enter a valid project number.")

        except ValueError:
            print("Please enter a whole number.")


if __name__ == "__main__":

    display_saved_projects()

    loaded_project = select_and_load_project()

    if loaded_project:

        print("\n========== LOADED PROJECT DETAILS ==========")

        print("Topic:", loaded_project["requirements"]["topic"])

        print("\nApproved Prompt:")
        print(loaded_project["approved_prompt"])

        print("\nGenerated Content:")
        print(loaded_project["final_content"])

        print("\n============================================")

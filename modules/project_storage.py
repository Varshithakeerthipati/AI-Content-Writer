
"""
Project Storage Module

Responsibilities:
1. Save completed content projects.
2. Store user requirements and prompts.
3. Store generated content.
4. Load previously saved projects.
"""

import json
import os

from datetime import datetime


PROJECTS_DIR = os.path.join("storage", "projects")


def save_project(requirements, initial_prompt,
                 approved_prompt, final_content):

    """
    Save a completed content project as a JSON file.
    """

    try:

        os.makedirs(PROJECTS_DIR, exist_ok=True)

  
        project_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

        project = {
            "project_id": project_id,
            "created_at": datetime.now().isoformat(),

            "requirements": requirements,

            "initial_prompt": initial_prompt,

            "approved_prompt": approved_prompt,

            "final_content": final_content
        }

        filename = f"{project_id}.json"

        filepath = os.path.join(PROJECTS_DIR, filename)

        with open(filepath, "w", encoding="utf-8") as file:

            json.dump(
                project,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"\nProject saved successfully!")
        print(f"Project ID: {project_id}")

        return project_id

    except Exception as error:

        print(f"Error saving project: {error}")

        return None


def load_project(project_id):

    """
    Load a previously saved project using its ID.
    """

    filename = f"{project_id}.json"

    filepath = os.path.join(PROJECTS_DIR, filename)

    if not os.path.isfile(filepath):

        print("Project not found.")

        return None

    try:

        with open(filepath, "r", encoding="utf-8") as file:

            project = json.load(file)

        return project

    except (OSError, json.JSONDecodeError) as error:

        print(f"Error loading project: {error}")

        return None


def list_projects():

    """
    Return a list of all saved projects.
    """

    os.makedirs(PROJECTS_DIR, exist_ok=True)

    projects = []

    for filename in os.listdir(PROJECTS_DIR):

        if filename.endswith(".json"):

            filepath = os.path.join(PROJECTS_DIR, filename)

            try:

                with open(filepath, "r", encoding="utf-8") as file:

                    project = json.load(file)

                    projects.append({
                        "project_id": project.get("project_id"),
                        "created_at": project.get("created_at"),
                        "topic": project.get("requirements", {}).get("topic")
                    })

            except (OSError, json.JSONDecodeError):
                continue

    return sorted(
        projects,
        key=lambda item: item["created_at"] or "",
        reverse=True
    )


if __name__ == "__main__":

    sample_requirements = {
        "topic": "Artificial Intelligence in Healthcare",
        "target_audience": "Beginners",
        "content_type": "Blog article",
        "tone": "Professional",
        "word_count": 500,
        "keywords": "AI, healthcare",
        "additional_instructions": "Include examples"
    }

    sample_initial_prompt = "Write about AI in healthcare."

    sample_approved_prompt = (
        "Write a detailed professional article about "
        "AI in healthcare for beginners."
    )

    sample_final_content = (
        "Artificial intelligence is transforming healthcare..."
    )

    saved_id = save_project(
        sample_requirements,
        sample_initial_prompt,
        sample_approved_prompt,
        sample_final_content
    )

    if saved_id:

  
        loaded_project = load_project(saved_id)

        if loaded_project:

            print("\n========== LOADED PROJECT ==========")

            print("Topic:",
                  loaded_project["requirements"]["topic"])

            print("Content:",
                  loaded_project["final_content"])

        print("\n========== SAVED PROJECTS ==========")

        for project in list_projects():

            print(project)

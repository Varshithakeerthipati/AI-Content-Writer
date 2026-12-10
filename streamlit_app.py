
import streamlit as st

from modules.prompt_builder import build_prompt
from modules.prompt_generator import generate_professional_prompt
from modules.content_generator import generate_content
from modules.content_editor import edit_content
from modules.project_storage import save_project, list_projects, load_project


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Content Writer",
    page_icon="✍️",
    layout="wide"
)

st.title("✍️ AI Content Writer")

st.caption(
    "Create, improve, edit and manage professional content with AI."
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "requirements": None,
    "initial_prompt": None,
    "approved_prompt": None,
    "final_content": None,
    "project_saved": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section:",
    ["Dashboard", "Create Content", "Saved Projects"]
)


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.header("Welcome to AI Content Writer")

    st.write(
        "Your AI-powered workspace for creating and "
        "managing professional content."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.info("📝 Create professional content")

    with col2:
        st.info("📁 Manage your saved projects")

    st.subheader("How it works")

    st.markdown("""
    1. Enter your content requirements.
    2. Generate a professional writing prompt.
    3. Review and approve the prompt.
    4. Generate content using AI.
    5. Edit and save your content.
    """)


# --------------------------------------------------
# CREATE CONTENT
# --------------------------------------------------

elif page == "Create Content":

    st.header("Create New Content")

    # STEP 1: COLLECT REQUIREMENTS

    with st.form("content_form"):

        topic = st.text_input(
            "Topic",
            placeholder="Example: Artificial Intelligence in Healthcare"
        )

        audience = st.text_input(
            "Target Audience",
            placeholder="Example: College Students"
        )

        content_type = st.selectbox(
            "Content Type",
            [
                "Blog Article",
                "YouTube Script",
                "Social Media Post",
                "Research Report"
            ]
        )

        tone = st.selectbox(
            "Tone",
            [
                "Professional",
                "Informative",
                "Conversational",
                "Creative",
                "Persuasive",
                "Humorous"
            ]
        )

        word_count = st.number_input(
            "Target Word Count",
            min_value=100,
            max_value=5000,
            value=1000,
            step=100
        )

        keywords = st.text_input(
            "SEO Keywords",
            placeholder="AI, healthcare, technology"
        )

        additional_instructions = st.text_area(
            "Additional Instructions",
            placeholder="Enter any specific requirements..."
        )

        submitted = st.form_submit_button(
            "Build Professional Prompt",
            use_container_width=True
        )

    if submitted:

        if not topic.strip() or not audience.strip():
            st.error("Please enter both a topic and target audience.")

        else:

            requirements = {
                "topic": topic,
                "target_audience": audience,
                "content_type": content_type,
                "tone": tone,
                "word_count": int(word_count),
                "keywords": keywords,
                "additional_instructions": additional_instructions
            }

            initial_prompt = build_prompt(requirements)

            professional_prompt = generate_professional_prompt(
                initial_prompt
            )

            st.session_state.requirements = requirements
            st.session_state.initial_prompt = initial_prompt
            st.session_state.approved_prompt = professional_prompt
            st.session_state.final_content = None
            st.session_state.project_saved = False

            st.success("Professional prompt created!")


    # STEP 2: REVIEW PROMPT

    if st.session_state.approved_prompt:

        st.divider()

        st.subheader("Step 2: Review Your Prompt")

        edited_prompt = st.text_area(
            "You can modify the prompt before generating content:",
            value=st.session_state.approved_prompt,
            height=300
        )

        if st.button("Approve Prompt"):

            if edited_prompt.strip():

                st.session_state.approved_prompt = edited_prompt.strip()

                st.success("Prompt approved!")

            else:
                st.error("The prompt cannot be empty.")


        # STEP 3: GENERATE CONTENT

        if st.button(
            "Generate Content with AI",
            type="primary",
            use_container_width=True
        ):

            with st.spinner("AI is generating your content..."):

                result = generate_content(
                    st.session_state.approved_prompt
                )

            if result:

                st.session_state.final_content = result
                st.session_state.project_saved = False

                st.success("Content generated successfully!")

            else:
                st.error("Content generation failed. Please try again.")


    # STEP 4: DISPLAY AND EDIT CONTENT

    if st.session_state.final_content:

        st.divider()

        st.subheader("Step 3: Generated Content")

        edited_content = st.text_area(
            "Your generated content:",
            value=st.session_state.final_content,
            height=400
        )

        st.session_state.final_content = edited_content

        edit_instruction = st.text_input(
            "How would you like to improve this content?",
            placeholder="Example: Make the introduction more engaging."
        )

        if st.button("Improve Content with AI"):

            if not edit_instruction.strip():

                st.warning("Please enter an editing instruction.")

            else:

                with st.spinner("Improving your content..."):

                    revised_content = edit_content(
                        st.session_state.final_content,
                        edit_instruction
                    )

                if revised_content:

                    st.session_state.final_content = revised_content
                    st.session_state.project_saved = False

                    st.success("Content improved successfully!")

                    st.rerun()

                else:
                    st.error("Editing failed. Please try again.")


        # STEP 5: SAVE PROJECT

        if st.button("Save Project", use_container_width=True):

            try:

                project_id = save_project(
                    st.session_state.requirements,
                    st.session_state.initial_prompt,
                    st.session_state.approved_prompt,
                    st.session_state.final_content
                )

                st.session_state.project_saved = True

                st.success(f"Project saved! Project ID: {project_id}")

            except Exception as error:

                st.error(f"Could not save project: {error}")


# --------------------------------------------------
# SAVED PROJECTS
# --------------------------------------------------


# --------------------------------------------------
# SAVED PROJECTS
# --------------------------------------------------

elif page == "Saved Projects":

    st.header("📚 Your Saved Projects")

    projects = list_projects()

    if not projects:

        st.info("No saved projects found yet.")

    else:

        st.write(f"You have {len(projects)} saved projects.")

        project_ids = [
            project["project_id"] for project in projects
        ]

        selected_id = st.selectbox(
            "Choose a project:",
            project_ids,
            format_func=lambda project_id: next(
                (
                    f"{project.get('topic', 'Untitled')} "
                    f"— {project.get('created_at', '')}"
                    for project in projects
                    if project["project_id"] == project_id
                ),
                project_id
            )
        )

        if st.button("Open Project", type="primary"):

            project = load_project(selected_id)

            if project:
                st.session_state.loaded_project = project
                st.rerun()

            else:
                st.error("Could not load this project.")

        # DISPLAY LOADED PROJECT

        project = st.session_state.get("loaded_project")

        if project:

            requirements = project.get("requirements", {})

            st.divider()

            st.title(requirements.get("topic", "Untitled Project"))

            st.caption(
                f"{requirements.get('content_type', 'Content')} "
                f" | {requirements.get('tone', 'No tone specified')} "
                f" | {project.get('created_at', '')}"
            )

            st.divider()

            st.subheader("Generated Article")

            article = project.get("final_content", "")

            if article:
                st.markdown(article)
            else:
                st.info("No generated content found in this project.")

            with st.expander("View Project Details"):

                st.write("**Target Audience:**",
                         requirements.get("target_audience", ""))

                st.write("**Word Count:**",
                         requirements.get("word_count", ""))

                st.write("**Keywords:**",
                         requirements.get("keywords", ""))

                st.write("**Additional Instructions:**",
                         requirements.get("additional_instructions", ""))

                st.subheader("Approved Prompt")

                st.text(project.get("approved_prompt", ""))


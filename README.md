# AI Content Writer

An AI-powered content generation application that helps users create, improve, edit, and manage professional written content using Large Language Models (LLMs).

## Live Demo

**Try the application:** https://ai-content-writer-fvbrqdazwfddk7p6tne45j.streamlit.app/

## Features

- **Prompt Engineering:** Builds structured writing prompts based on user requirements.
- **AI Content Generation:** Generates content using Google's Gemini API.
- **Local AI Support:** Supports locally running Ollama models.
- **Content Editing:** Improves generated content based on user instructions.
- **Project Management:** Saves and loads content projects.
- **Interactive Interface:** Provides a user-friendly interface built with Streamlit.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Ollama
- Git and GitHub

## Application Workflow

1. Enter content requirements such as topic, audience, tone, format, and keywords.
2. Generate a structured professional prompt.
3. Review and modify the prompt.
4. Generate content using an AI model.
5. Edit and improve the generated content.
6. Save and retrieve projects.

## Project Structure

```text
AI Content Writer/
├── config/
├── modules/
│   ├── input_handler.py
│   ├── prompt_builder.py
│   ├── prompt_generator.py
│   ├── content_generator.py
│   ├── content_editor.py
│   ├── project_storage.py
│   └── project_manager.py
├── prompts/
├── storage/
├── .streamlit/
├── app.py
├── streamlit_app.py
├── requirements.txt
├──tests/
│  ├──test_ollama.py
│  ├──test_prompt_generator.py
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Varshithakeerthipati/AI-Content-Writer
cd "AI Content Writer"
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your Gemini API key in `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "YOUR_API_KEY"
```

Run the application:

```bash
streamlit run streamlit_app.py
```

For local Ollama usage, install Ollama and configure a supported local model.

## Security

API keys are stored in Streamlit Secrets and should never be committed to GitHub.

## Future Improvements

- Persistent cloud database for saved projects.
- Download generated content as PDF or DOCX.
- Additional AI model integrations.
- More advanced content templates.

## Author

Developed as a Python and Generative AI project to explore prompt engineering, LLM integration, content generation, and application deployment.

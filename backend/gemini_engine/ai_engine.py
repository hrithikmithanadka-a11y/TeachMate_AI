from .config import client, MODEL_NAME
from .prompts import create_explanation_prompt

SUPPORTED_LANGUAGES = {
    "en": "English",
    "kn": "Kannada",
    "hi": "Hindi"
}


def get_supported_language(language="en"):
    if language not in SUPPORTED_LANGUAGES:
        return "en"
    return language


def generate_answer(prompt, context="", language="en"):
    language = get_supported_language(language)
    language_name = SUPPORTED_LANGUAGES[language]

    full_prompt = f"""
You are TeachMate AI, an educational assistant for teachers.

Answer the teacher's request clearly and accurately.
Use simple language suitable for school students.
Respond entirely in {language_name}.

Teacher's request:
{prompt}

Study material:
{context if context else "No study material provided."}

Provide a helpful, well-organized answer.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=full_prompt
    )

    return response.text or "No response was generated."


def generate_explanation(topic, grade, learning_goals):
    prompt = create_explanation_prompt(topic, grade, learning_goals)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text or "No explanation was generated."
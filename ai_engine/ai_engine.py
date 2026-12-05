from .config import client, MODEL_NAME
from .prompts import create_explanation_prompt


SUPPORTED_LANGUAGES = {
    "en": "English",
    "kn": "Kannada",
    "hi": "Hindi"
}


def generate_answer(prompt, context="", language="en"):

    if language not in SUPPORTED_LANGUAGES:
        language = "en"

    language_name = SUPPORTED_LANGUAGES[language]

    full_prompt = f"""
    You are TeachMate AI, an educational assistant for teachers.

    Answer the teacher's request in {language_name}.

    Use simple language suitable for the requested class.
    If study material is provided, use it as the main reference.

    Teacher's request:
    {prompt}

    Study material:
    {context if context else "No study material provided."}

    Give a clear, useful educational answer.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=full_prompt
    )

    return response.text


def generate_explanation(topic, grade, learning_goals, language="en"):

    language_name = SUPPORTED_LANGUAGES.get(language, "English")

    prompt = create_explanation_prompt(
        topic,
        grade,
        learning_goals
    )

    prompt += f"\nWrite the complete explanation in {language_name}."

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
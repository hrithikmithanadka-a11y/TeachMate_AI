from .config import client, MODEL_NAME


def generate_lesson_plan(
    topic,
    learning_goals,
    grade,
    duration,
    language="en"
):
    language_names = {
        "en": "English",
        "kn": "Kannada",
        "hi": "Hindi"
    }

    output_language = language_names.get(language, "English")

    prompt = f"""
You are an expert AI teaching assistant.

Create a classroom-ready lesson plan.

Topic: {topic}
Learning Goals: {learning_goals}
Class/Grade: {grade}
Duration: {duration} minutes

Write the complete lesson plan in {output_language}.

Include:
1. Lesson objectives
2. Introduction
3. Teaching explanation
4. Classroom activities
5. Required teaching materials
6. Assessment questions
7. Conclusion

Use simple and clear language.
Make the lesson suitable for the given class level.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
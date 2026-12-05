import os
from dotenv import load_dotenv
from google import genai

# Load Gemini API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_lesson_plan(topic, learning_goals, grade, duration):

    prompt = f"""
    You are an AI teaching assistant.

    Prepare a classroom-ready lesson plan using the
    following information.

    Topic: {topic}
    Learning Goals: {learning_goals}
    Class/Grade: {grade}
    Duration: {duration} minutes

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

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"Error generating lesson plan: {error}"
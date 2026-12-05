from .config import client, MODEL_NAME


def generate_differentiated_activities(topic, learning_goals, grade):

    prompt = f"""
    You are an AI teaching assistant.

    Create differentiated classroom activities.

    Topic: {topic}
    Learning Goals: {learning_goals}
    Class: {grade}

    Create two levels:

    LEVEL 1: BEGINNER
    - Simple explanations
    - Basic activities
    - Easy exercises
    - Guided learning
    - Simple questions

    LEVEL 2: ADVANCED
    - Challenging activities
    - Critical thinking tasks
    - Problem-solving exercises
    - Application-based questions
    - Independent learning tasks

    Keep both levels related to the same topic
    and learning goals.

    Use classroom-friendly language.
    Make the activities practical for teachers.
    """

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"Activity generation failed: {error}"
def create_explanation_prompt(topic, grade, learning_goals):

    return f"""
    You are an educational AI assistant.

    Explain the following topic for students.

    Topic: {topic}
    Class: {grade}
    Learning Goals: {learning_goals}

    Prepare the explanation with:

    1. Introduction to the topic
    2. Simple definition
    3. Step-by-step explanation
    4. Important points
    5. Real-life examples
    6. Short summary

    Use simple language suitable for the
    selected class.

    Avoid unnecessarily difficult words.
    """
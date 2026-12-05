from .config import client, MODEL_NAME


def generate_mcqs(topic, grade, number_of_questions=5):

    prompt = f"""
    Generate {number_of_questions} multiple-choice
    questions for the topic: {topic}.

    Class: {grade}

    For every question provide:
    1. Question
    2. Four options (A, B, C, D)
    3. Correct answer
    4. Short explanation

    Make the questions suitable for the class level.
    """

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"MCQ generation failed: {error}"


def generate_question_paper(
    topic,
    grade,
    total_marks=20
):

    prompt = f"""
    Create a classroom question paper.

    Topic: {topic}
    Class: {grade}
    Total Marks: {total_marks}

    Include:
    1. Multiple-choice questions
    2. Short-answer questions
    3. Long-answer questions

    Clearly mention marks for each question.

    After the question paper, create a separate
    ANSWER GUIDE.

    Include answers and marking points.

    Keep the question paper and answer guide
    clearly separated so the teacher can edit
    them independently.

    Ensure the marks add up to {total_marks}.
    """

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"Question paper generation failed: {error}"
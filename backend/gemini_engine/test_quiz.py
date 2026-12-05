from ai_engine.quiz_generator import generate_mcqs

print("Generating MCQs...")

result = generate_mcqs(
    topic="Photosynthesis",
    grade="Class 7",
    number_of_questions=5
)

print("\nGENERATED MCQS:\n")
print(result)
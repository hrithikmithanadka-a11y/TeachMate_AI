from ai_engine.quiz_generator import generate_question_paper

print("Generating Question Paper...")

result = generate_question_paper(
    topic="Photosynthesis",
    grade="Class 7",
    total_marks=20
)

print("\nQUESTION PAPER AND ANSWER GUIDE:\n")
print(result)
from ai_engine.lesson_generator import generate_lesson_plan

print("Generating Lesson Plan...")

result = generate_lesson_plan(
    topic="Photosynthesis",
    learning_goals="Understand how plants prepare their food",
    grade="Class 7",
    duration=40
)

print("\nGENERATED LESSON PLAN:\n")
print(result)
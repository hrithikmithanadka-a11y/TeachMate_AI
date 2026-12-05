from ai_engine.ai_engine import generate_explanation

print("Generating Topic Explanation...")

result = generate_explanation(
    topic="Photosynthesis",
    grade="Class 7",
    learning_goals="Understand how plants prepare food"
)

print("\nGENERATED EXPLANATION:\n")
print(result)
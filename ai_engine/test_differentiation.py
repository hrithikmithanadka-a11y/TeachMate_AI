from ai_engine.differentiation import generate_differentiated_activities

print("Generating Beginner and Advanced Activities...")

result = generate_differentiated_activities(
    topic="Photosynthesis",
    learning_goals="Understand how plants prepare food",
    grade="Class 7"
)

print("\nGENERATED ACTIVITIES:\n")
print(result)
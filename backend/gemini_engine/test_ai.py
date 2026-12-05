from .config import client, MODEL_NAME

print("Testing Gemini API connection...")

try:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents="Say Hello! TechMate AI is ready."
    )

    print("\nGemini API connected successfully!")
    print("Gemini response:")
    print(response.text)

except Exception as e:
    print("\nGemini API connection failed.")
    print("Error:", e)
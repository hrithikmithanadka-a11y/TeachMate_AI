# ==========================================
# TeachMate AI - AI Engine
# Multilingual Support: English, Kannada, Hindi
# ==========================================

SUPPORTED_LANGUAGES = {
    "en": "English",
    "kn": "Kannada",
    "hi": "Hindi"
}


# Temporary multilingual response messages
MESSAGES = {
    "en": {
        "request": "Your teaching request",
        "material": "Study material",
        "response": "AI-generated lesson content will appear here after connecting the AI model."
    },

    "kn": {
        "request": "ನಿಮ್ಮ ಬೋಧನಾ ವಿನಂತಿ",
        "material": "ಅಧ್ಯಯನ ಸಾಮಗ್ರಿ",
        "response": "AI ಮಾದರಿಯನ್ನು ಸಂಪರ್ಕಿಸಿದ ನಂತರ AI ರಚಿಸಿದ ಪಾಠದ ವಿಷಯ ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ."
    },

    "hi": {
        "request": "आपका शिक्षण अनुरोध",
        "material": "अध्ययन सामग्री",
        "response": "AI मॉडल से जुड़ने के बाद AI द्वारा तैयार पाठ की सामग्री यहां दिखाई देगी।"
    }
}


def get_supported_language(language="en"):
    """
    Returns a supported language code.
    Defaults to English if the selected language is invalid.
    """
    if language not in SUPPORTED_LANGUAGES:
        return "en"

    return language


def generate_answer(prompt, context="", language="en"):
    """
    Generates a temporary multilingual response.

    Parameters:
        prompt: Teacher's question or request.
        context: Extracted PDF or study material.
        language: en, kn, or hi.

    Returns:
        A response in the selected language.
    """

    # Check selected language
    language = get_supported_language(language)

    # Get translations
    messages = MESSAGES[language]

    # Handle empty prompt
    if not prompt or not prompt.strip():
        return messages["response"]

    # Prepare temporary response
    answer = f"""
{messages["request"]}: {prompt}

{messages["material"]}: {context if context else "No study material provided."}

{messages["response"]}
"""

    return answer.strip()
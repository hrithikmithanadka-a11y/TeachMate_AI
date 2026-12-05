SUPPORTED_LANGUAGES = {
    "en": "English",
    "kn": "Kannada",
    "hi": "Hindi"
}

def get_language_name(language):
    return SUPPORTED_LANGUAGES.get(language, "English")


def get_language_instruction(language):
    language_name = get_language_name(language)

    return (
        f"Generate the complete response in {language_name}. "
        f"Use clear, natural language suitable for teachers and students. "
        f"Keep educational terminology accurate."
    )
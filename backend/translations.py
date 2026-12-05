TRANSLATIONS = {
    "en": {
        "success": "Your lesson plan was generated successfully.",
        "error": "Something went wrong. Please try again."
    },

    "kn": {
        "success": "ನಿಮ್ಮ ಪಾಠ ಯೋಜನೆಯನ್ನು ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಲಾಗಿದೆ.",
        "error": "ಏನೋ ತಪ್ಪಾಗಿದೆ. ದಯವಿಟ್ಟು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ."
    },

    "hi": {
        "success": "आपकी पाठ योजना सफलतापूर्वक तैयार की गई है।",
        "error": "कुछ गलत हुआ। कृपया फिर से प्रयास करें।"
    }
}


def get_message(key, language="en"):
    selected = TRANSLATIONS.get(language, TRANSLATIONS["en"])
    return selected.get(key, TRANSLATIONS["en"].get(key, ""))
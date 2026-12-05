# ==========================================
# TeachMate AI - Flask Backend
# Multilingual Support: English, Kannada, Hindi
# ==========================================

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os

from pdf_processor import extract_pdf_text
from gemini_engine.ai_engine import generate_answer, get_supported_language
from gemini_engine.lesson_generator import generate_lesson_plan
from gemini_engine.ai_engine import generate_answer
from ppt_generator import generate_ppt_from_text

app = Flask(__name__)

CORS(app)


# Maximum upload size: 10 MB
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

# Upload folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "..", "uploads")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# Supported languages
SUPPORTED_LANGUAGES = {
    "en": "English",
    "kn": "Kannada",
    "hi": "Hindi"
}


# ==========================================
# 1. Backend Health Check
# ==========================================

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "success",
        "message": "TeachMate AI backend is running!",
        "supported_languages": SUPPORTED_LANGUAGES
    })


# ==========================================
# 2. Multilingual AI Chat
# ==========================================

@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}

    prompt = data.get("prompt", "").strip()
    context = data.get("context", "")

    # Receive selected language
    language = data.get("language", "en")

    # Validate language
    if language not in SUPPORTED_LANGUAGES:
        return jsonify({
            "status": "error",
            "error": "Unsupported language. Use en, kn, or hi."
        }), 400

    if not prompt:
        return jsonify({
            "status": "error",
            "error": "Please enter a question"
        }), 400

    try:

        # Generate response in selected language
        answer = generate_answer(
            prompt,
            context,
            language=language
        )

        return jsonify({
            "status": "success",
            "language": language,
            "language_name": SUPPORTED_LANGUAGES[language],
            "answer": answer
        })

    except Exception:

        app.logger.exception("Chat generation failed")

        return jsonify({
            "status": "error",
            "error": "Unable to generate an answer"
        }), 500

# ==========================================
# 3. AI Lesson Planner
# ==========================================

@app.route("/api/generate-lesson", methods=["POST"])
def generate_lesson():

    data = request.get_json(silent=True) or {}

    topic = data.get("topic", "").strip()
    learning_goals = data.get(
        "learning_goals",
        data.get("objectives", "")
    ).strip()

    grade = data.get("grade", "").strip()
    duration = data.get("duration", "").strip()
    language = data.get("language", "en")

    if language not in SUPPORTED_LANGUAGES:
        return jsonify({
            "status": "error",
            "error": "Unsupported language"
        }), 400

    if not topic or not grade or not duration:
        return jsonify({
            "status": "error",
            "error": "Please provide topic, grade and duration."
        }), 400

    try:
        lesson = generate_lesson_plan(
            topic=topic,
            learning_goals=learning_goals,
            grade=grade,
            duration=duration,
            language=language
        )

        return jsonify({
            "status": "success",
            "content": lesson,
            "language": language
        })

    except Exception:
        app.logger.exception("Lesson generation failed")

        return jsonify({
            "status": "error",
            "error": "Unable to generate lesson plan."
        }), 500
# ==========================================
# 3. Upload and Process PDF
# ==========================================
@app.route("/api/upload", methods=["POST"])
def upload_pdf():

    if "file" not in request.files:
        return jsonify({"status": "error", "error": "No file uploaded"}), 400

    file = request.files["file"]

    if not file.filename:
        return jsonify({"status": "error", "error": "Please select a file"}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"status": "error", "error": "Only PDF files are allowed"}), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"status": "error", "error": "Invalid filename"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, filename)

    try:
        file.save(filepath)

        # Extract text from PDF
        extracted_text = extract_pdf_text(filepath)

        if not extracted_text or not extracted_text.strip():
            return jsonify({
                "status": "error",
                "error": "No readable text found. The PDF may need OCR."
            }), 422

        # Get requested number of slides
        slides = int(request.form.get("slides", 5))

        if slides < 1 or slides > 30:
            return jsonify({
                "status": "error",
                "error": "Choose between 1 and 30 slides."
            }), 400

        # Generate PowerPoint from extracted PDF text
        ppt_path = generate_ppt_from_text(
            text=extracted_text,
            presentation_title=os.path.splitext(filename)[0],
            num_slides=slides,
            difficulty="basic"
        )

        ppt_filename = os.path.basename(ppt_path)

        return jsonify({
            "status": "success",
            "message": "PDF converted into PowerPoint successfully!",
            "filename": ppt_filename,
            "download_url": "/api/download-ppt/" + ppt_filename
        })

    except Exception:
        app.logger.exception("PDF to PowerPoint conversion failed")

        return jsonify({
            "status": "error",
            "error": "Unable to convert PDF into PowerPoint."
        }), 500
# ==========================================
# 4. Handle Large File Errors
# ==========================================

@app.errorhandler(413)
def file_too_large(error):

    return jsonify({
        "status": "error",
        "error": "File size exceeds the 10 MB limit."
    }), 413
@app.route("/api/generate-assessment", methods=["POST"])
def generate_assessment():
    data = request.get_json(silent=True) or {}

    subject = data.get("subject", "Science")
    grade = data.get("grade", "6")
    topic = data.get("topic", "").strip()
    questions = data.get("questions", "5")
    assessment_type = data.get("type", "Multiple Choice")
    language = data.get("contentLanguage", data.get("language", "en"))

    if not topic:
        return jsonify({
            "status": "error",
            "error": "Please enter a topic."
        }), 400

    language_names = {
        "en": "English",
        "kn": "Kannada",
        "hi": "Hindi"
    }

    if language not in language_names:
        return jsonify({
            "status": "error",
            "error": "Unsupported language."
        }), 400

    prompt = f"""
Create a school assessment for teachers.

Subject: {subject}
Class: {grade}
Topic: {topic}
Number of Questions: {questions}
Assessment Type: {assessment_type}

Write the assessment in {language_names[language]}.

Include:
1. Clear instructions
2. The requested number of questions
3. Correct answers in a separate answer key
4. Marks for each question

Use simple language suitable for the given class.
"""

    try:
        answer = generate_answer(
            prompt,
            context="",
            language=language
        )

        return jsonify({
            "status": "success",
            "content": answer,
            "language": language
        })

    except Exception:
        app.logger.exception("Assessment generation failed")
        return jsonify({
            "status": "error",
            "error": "Unable to generate assessment."
        }), 500
# ==========================================
# Generate PowerPoint Presentation
# ==========================================

@app.route("/api/generate-ppt", methods=["POST"])
def generate_ppt():
    data = request.get_json(silent=True) or {}

    topic = data.get("topic", "").strip()
    subject = data.get("subject", "Science")
    grade = data.get("grade", "6")
    slides = data.get("slides", "5")
    style = data.get("style", "Simple")
    language = data.get("contentLanguage", data.get("language", "en"))

    language_names = {
        "en": "English",
        "kn": "Kannada",
        "hi": "Hindi"
    }

    if not topic:
        return jsonify({
            "status": "error",
            "error": "Please enter a topic."
        }), 400

    if language not in language_names:
        return jsonify({
            "status": "error",
            "error": "Unsupported language."
        }), 400

    prompt = f"""
Create presentation content for a school teacher.

Topic: {topic}
Subject: {subject}
Class: {grade}
Presentation style: {style}
Write in {language_names[language]}.

Create clear headings and concise bullet points for each slide.
Make the content suitable for the given class.
"""

    try:
        content = generate_answer(
            prompt,
            context="",
            language=language
        )

        file_path = generate_ppt_from_text(
            text=content,
            presentation_title=f"{topic} - Class {grade}",
            num_slides=int(slides),
            difficulty="basic"
        )

        return jsonify({
            "status": "success",
            "message": "Presentation generated successfully.",
            "content": content,
            "filename": os.path.basename(file_path),
            "download_url": "/api/download-ppt/" + os.path.basename(file_path)
        })

    except Exception:
        app.logger.exception("PowerPoint generation failed")
        return jsonify({
            "status": "error",
            "error": "Unable to generate presentation."
        }), 500


@app.route("/api/download-ppt/<filename>", methods=["GET"])
def download_ppt(filename):
    from flask import send_from_directory
    from ppt_generator import GENERATED_FOLDER
    generated_folder = GENERATED_FOLDER
    safe_filename = os.path.basename(filename)

    return send_from_directory(
        generated_folder,
        safe_filename,
        as_attachment=True
    )
@app.route("/api/generate-activity", methods=["POST"])
def generate_activity():
    data = request.get_json(silent=True) or {}
    topic = data.get("topic", "").strip()
    grade = data.get("grade", "").strip()
    activity_type = data.get("activityType", "Group Activity")
    difficulty = data.get("difficulty", "Easy")
    duration = data.get("duration", "15")
    language = data.get("language", "en")

    if not topic or not grade:
        return jsonify({
            "status": "error",
            "error": "Please provide topic and grade."
        }), 400

    language_names = {
        "en": "English",
        "kn": "Kannada",
        "hi": "Hindi"
    }

    if language not in language_names:
        language = "en"

    prompt = f"""
Create a classroom learning activity for teachers.

Topic: {topic}
Class: {grade}
Activity Type: {activity_type}
Difficulty: {difficulty}
Duration: {duration} minutes

Write the activity in {language_names[language]}.

Include:
1. Activity title
2. Learning objectives
3. Materials required
4. Step-by-step instructions
5. Student participation
6. Assessment method
7. Expected learning outcomes

Use simple language suitable for the class.
"""

    try:
        answer = generate_answer(
            prompt,
            context="",
            language=language
        )

        return jsonify({
            "status": "success",
            "content": answer,
            "language": language
        })

    except Exception:
        app.logger.exception("Activity generation failed")
        return jsonify({
            "status": "error",
            "error": "Unable to generate activity."
        }), 500
# ==========================================
# 5. Run Flask Application
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
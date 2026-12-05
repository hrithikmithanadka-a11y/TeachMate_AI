import os
import uuid
from werkzeug.utils import secure_filename


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

ALLOWED_EXTENSIONS = {"pdf"}

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def create_upload_folder():
    """Create uploads folder if it does not exist."""
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Check whether the uploaded file is a PDF."""
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def save_uploaded_file(file):
    """
    Save an uploaded PDF safely.

    Returns:
        Full path of the saved PDF.
    """

    if file is None or not file.filename:
        raise ValueError("No file selected.")

    if not allowed_file(file.filename):
        raise ValueError("Only PDF files are allowed.")

    file_bytes = file.read()

    if not file_bytes:
        raise ValueError("The uploaded file is empty.")

    if len(file_bytes) > MAX_FILE_SIZE:
        raise ValueError("File size must not exceed 10 MB.")

    # Check that the uploaded file is a valid PDF
    if not file_bytes.startswith(b"%PDF-"):
        raise ValueError("The uploaded file is not a valid PDF.")

    create_upload_folder()

    original_name = secure_filename(file.filename)

    unique_name = f"{uuid.uuid4().hex}_{original_name}"

    file_path = os.path.join(UPLOAD_FOLDER, unique_name)

    with open(file_path, "wb") as output_file:
        output_file.write(file_bytes)

    return file_path


def delete_uploaded_file(file_path):
    """Delete an uploaded file."""

    if not file_path:
        return False

    absolute_path = os.path.abspath(file_path)

    if os.path.commonpath([UPLOAD_FOLDER, absolute_path]) != os.path.abspath(UPLOAD_FOLDER):
        raise ValueError("Invalid file path.")

    if os.path.isfile(absolute_path):
        os.remove(absolute_path)
        return True

    return False


def get_uploaded_files():
    """Return the list of uploaded PDF filenames."""

    create_upload_folder()

    return [
        filename
        for filename in os.listdir(UPLOAD_FOLDER)
        if filename.lower().endswith(".pdf")
    ]
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parents[3]

# Load the existing Gemini API key
ENV_FILE = PROJECT_DIR / "AI Integration" / ".env"
load_dotenv(ENV_FILE)

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Please check AI Integration/.env"
    )

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.1-flash-lite"
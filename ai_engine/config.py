import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load the .env file from the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

# Gemini model
MODEL_NAME = "gemini-3.5-flash-lite"
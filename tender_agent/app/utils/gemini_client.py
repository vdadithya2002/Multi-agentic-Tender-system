import os
from dotenv import load_dotenv, find_dotenv
from google import genai

# Load .env from repo (if present)
load_dotenv(find_dotenv())

def get_gemini_client():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "GOOGLE_API_KEY not found. Gemini requires API-key-based authentication."
        )
    client = genai.Client(api_key=api_key)
    return client
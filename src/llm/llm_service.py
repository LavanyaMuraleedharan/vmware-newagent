
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[2]

load_dotenv(ROOT / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")


# ============================================================
# GEMINI CLIENT
# ============================================================

def get_llm_client():
    """Create and return the Gemini client."""

    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing from .env")

    if not GEMINI_MODEL:
        raise ValueError("GEMINI_MODEL is missing from .env")

    return genai.Client(api_key=GEMINI_API_KEY)


# ============================================================
# SHARED LLM RESPONSE
# ============================================================

def generate_response(prompt, system_message=None):
    """Generate a response using Gemini."""

    client = get_llm_client()

    config = types.GenerateContentConfig(
        system_instruction=system_message,
        temperature=0.2
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=config
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip()


# ============================================================
# CONNECTION TEST
# ============================================================

def test_llm_connection():

    return generate_response(
        prompt="Reply with exactly: Gemini connection successful.",
        system_message="You are a helpful AI assistant."
    )


if __name__ == "__main__":

    print("=" * 60)
    print("GEMINI CONNECTION TEST")
    print("=" * 60)

    try:
        result = test_llm_connection()

        print("\nModel:", GEMINI_MODEL)
        print("Response:", result)
        print("\nGemini connection test completed.")

    except Exception as error:
        print("\nLLM CONNECTION FAILED")
        print(type(error).__name__, error)


import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")
client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-3.5-flash-lite"
def generate_response(prompt):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
if __name__ == "__main__":
    result = generate_response(
        "Introduce yourself as the AI assistant of AutoPilot AI."
    )
    print("Gemini API connected successfully!")
    print(result)

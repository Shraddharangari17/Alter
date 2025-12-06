import os
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()

client = Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_response(user_text: str, emotion="neutral"):
    try:
        prompt = f"You are ALTER, a highly friendly AI assistant. Keep responses short (1-2 sentences), helpful, casual, and positive, Emotion: {emotion}. User: {user_text}"

        response = client.models.generate_content(
            model="gemini-2.0-flash-lite-preview-02-05",
            contents=prompt,
        )

        # Extract and clean response text
        return response.text.strip()

    except Exception as e:
        print("❌ LLM ERROR:", e)
        return "Oops! I'm trying to reply, but something went wrong 😅"

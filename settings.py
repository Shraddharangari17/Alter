import os
from dotenv import load_dotenv

load_dotenv()

HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")

# Example model: instruction-tuned, friendly style
HF_LLM_MODEL = "mistralai/Mistral-7B-Instruct"  # or any instruct model
SENTIMENT_MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"

VOICE_RATE = 175
VOICE_VOLUME = 1.0
ASSISTANT_NAME = "ALTER"

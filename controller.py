from core.llm_chatbot import generate_response
from core.nlp_handler import NLPHandler

class Controller:
    def __init__(self):
        self.nlp = NLPHandler()

    def handle(self, user_text: str) -> str:
        if not user_text:
            return "I didn't hear you properly. Please speak again 😊"

        sentiment = self.nlp.detect_sentiment(user_text)
        reply = generate_response(user_text, sentiment)

        if not reply or reply.strip() == "":
            reply = "I understood you, but my brain is thinking slowly 😅"

        return reply

from textblob import TextBlob

class NLPHandler:
    def detect_sentiment(self, text: str) -> str:
        polarity = TextBlob(text).sentiment.polarity
        if polarity > 0.2:
            return "positive"
        elif polarity < -0.2:
            return "negative"
        return "neutral"

    def detect_intent(self, text: str) -> str:
        text = text.lower()
        if "delay" in text or "shipment" in text:
            return "predict_delay"
        if "attrition" in text or "employee" in text:
            return "predict_hr"
        if "search" in text or "find" in text:
            return "search"
        return "chat"

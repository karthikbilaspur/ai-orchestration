class SentimentAgent:
    def run(self, message: str) -> dict[str, str]:
        low = message.lower()
        angry_words = ["angry", "worst", "cheated", "fraud", "useless", "angry", "furious", "disgusted"]
        happy_words = ["thank", "great", "love", "happy", "awesome"]
        if any(w in low for w in angry_words) or message.isupper():
            return {"sentiment": "Angry", "reason": "Angry words / tone detected"}
        if any(w in low for w in happy_words):
            return {"sentiment": "Happy", "reason": "Positive words"}
        return {"sentiment": "Neutral", "reason": "No strong emotion"}

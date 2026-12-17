from agents.llm_client import LLMClient
from agents.prompts import TWEET_SYSTEM
class TweetAgent:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()
    def run(self, text: str) -> dict[str, object]:
        raw = self.client.complete(TWEET_SYSTEM, text[:6000])
        tweets = [l.strip() for l in raw.splitlines() if l.strip()]
        return {"raw": raw, "tweets": tweets, "count": len(tweets)}

import time, concurrent.futures
from typing import Any
from agents.tweet_agent import TweetAgent
from agents.youtube_agent import YouTubeAgent
from agents.instagram_agent import InstagramAgent
from utils.logger import log
class RepurposeOrchestrator:
    """Fan-out: 3 agents run in PARALLEL, then merge."""
    def __init__(self, client: Any = None):
        self.tweet = TweetAgent(client)
        self.youtube = YouTubeAgent(client)
        self.insta = InstagramAgent(client)
    def run(self, text: str) -> dict[str, Any]:
        start = time.time()
        log(f"Orchestrator started - input_len={len(text)} - parallel agents=3")
        if len(text.strip()) < 50:
            raise ValueError("Paste at least 50 characters to repurpose")
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
            f1 = ex.submit(self.tweet.run, text)
            f2 = ex.submit(self.youtube.run, text)
            f3 = ex.submit(self.insta.run, text)
            tweet = f1.result(); youtube = f2.result(); insta = f3.result()
        elapsed = round(time.time() - start, 1)
        log(f"Orchestrator done - total_time={elapsed}s")
        combined = f"# Repurposed Content\n\n## 🐦 Tweet Thread\n{tweet['raw']}\n\n## 🎥 YouTube\n{youtube['raw']}\n\n## 📸 Instagram\n{insta['raw']}"
        return {"tweet": tweet, "youtube": youtube, "instagram": insta, "combined": combined, "elapsed": elapsed}

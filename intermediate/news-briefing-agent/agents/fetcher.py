import json, pathlib
class Fetcher:
    def __init__(self, data_path: str = "data/sample_news.json"):
        self.data_path = data_path
    def fetch_one(self, topic: str) -> list:
        try:
            all_news = json.loads(pathlib.Path(self.data_path).read_text(encoding="utf-8"))
        except Exception:
            all_news = []
        out = [n for n in all_news if n["topic"].lower() == topic.lower()]
        if not out:
            out = [{"topic": topic, "title": f"No sample news for {topic} yet", "source": "Demo", "url": "", "text": f"Add real news for {topic} via NewsAPI / RSS. This is a demo placeholder."}]
        return out
    def fetch_all(self, topics: list) -> dict:
        return {t: self.fetch_one(t) for t in topics}

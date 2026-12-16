from agents.llm_client import LLMClient
from agents.prompts import SUMMARIZER_SYSTEM
class Summarizer:
    def __init__(self, client: LLMClient | None = None) -> None:
        self.client: LLMClient = client or LLMClient()

    def run(self, topic: str, stories: list[dict[str, str]]) -> dict[str, object]:
        ctx = "\n".join([f"- {s['title']} ({s['source']}): {s['text']}" for s in stories[:5]])
        raw = self.client.complete(SUMMARIZER_SYSTEM, f"Topic: {topic}\n{ctx}")
        if self.client.demo:
            top = stories[:3]
            brief = f"## {topic}\n\n**Top stories:**\n" + "\n".join([f"- {s['title']} - {s['text'][:120]}..." for s in top]) + f"\n\n**Why it matters:** {topic} is moving fast - these 3 stories show the trend.\n\n**What to watch:** Next update on {top[0]['title'] if top else topic}." 
        else:
            brief = f"## {topic}\n\n{raw}"
        return {"topic": topic, "brief": brief, "count": len(stories)}

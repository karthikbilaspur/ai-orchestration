from agents.llm_client import LLMClient
from agents.prompts import MODERATOR_SYSTEM


class Moderator:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()

    def run(self, debates: dict[str, dict[str, str]]) -> dict[str, str]:
        ctx = "\n".join([f"{k}: {v['argument'][:400]}" for k, v in debates.items()])
        raw = self.client.complete(MODERATOR_SYSTEM, ctx)
        if self.client.demo:
            summary = "MODERATOR SUMMARY\n\nAGREE: All 3 agree AI changes writing - question is how to use it.\nDISAGREE: Pro says it helps, Con says it harms, Practical says it depends on boundaries.\nKEY CLASH: Speed vs Originality - is faster draft worth risk to voice?"
        else:
            summary = raw
        return {"summary": summary, "raw": raw}

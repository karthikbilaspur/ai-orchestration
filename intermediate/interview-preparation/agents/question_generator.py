from typing import Optional

from agents.llm_client import LLMClient
from agents.prompts import QUESTION_SYSTEM


class QuestionGenerator:
    def __init__(self, client: Optional[LLMClient] = None) -> None:
        self.client = client or LLMClient()
    def run(self, jd: str, resume: str) -> list[dict[str, object]]:
        raw = self.client.complete(QUESTION_SYSTEM, f"JD: {jd}\nResume: {resume}")
        if self.client.demo:
            qs = [
                ("Technical", "How do you structure a scene so dialogue reveals character without explaining it?"),
                ("Technical", "Walk me through your research process for a historical script like Maratha navy."),
                ("Technical", "How do you rewrite a scene after director feedback you disagree with?"),
                ("Technical", "How do you use AI tools in writing without losing your voice?"),
                ("Behavioural", "Tell me about a time you missed a deadline. What happened?"),
                ("Behavioural", "Tell me about a time you got harsh feedback on your writing."),
                ("Behavioural", "Tell me about a time you had to convince a director to keep a quiet scene."),
                ("Situational", "If a director asks you to add melodrama you hate, what do you do?"),
                ("Situational", "If you have 24 hours to write a 10-min YouTube script, what is your plan?"),
                ("Situational", "If your main character is not working in edit, how do you fix it?"),
            ]
            return [{"id": i+1, "type": t, "question": q} for i,(t,q) in enumerate(qs)]
        lines=[l.strip() for l in raw.splitlines() if l.strip()]
        return [{"id": i+1, "type": "General", "question": l} for i,l in enumerate(lines[:10])]

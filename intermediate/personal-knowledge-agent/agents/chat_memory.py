class ChatMemory:
    """Keeps last Q/A + resolves follow-ups like 'What about Arya?'"""
    def __init__(self):
        self.history: list[dict[str, str]] = []  # list of {q, a}
        self.last_topic = ""
    def add(self, q: str, a: str):
        self.history.append({"q": q, "a": a})
        # crude topic: last named entity in question
        for name in ["Kabir", "Arya", "Maratha"]:
            if name.lower() in q.lower():
                self.last_topic = name
    def resolve(self, q: str) -> str:
        from utils.parser import is_followup
        if is_followup(q) and self.history:
            # If follow-up already has a name, keep it; else attach last topic
            return f"{q} (context: previous topic was {self.last_topic})"
        return q
    def get_history(self) -> list[dict[str, str]]:
        return self.history

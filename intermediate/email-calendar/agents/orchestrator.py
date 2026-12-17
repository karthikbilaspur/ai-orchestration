import time
from typing import Any

from agents.classifier import Classifier
from agents.calendar_checker import CalendarChecker
from agents.reply_drafter import ReplyDrafter
from agents.rescheduler import Rescheduler
from utils.logger import log
class EmailCalendarOrchestrator:
    def __init__(self, client: Any = None):
        self.classifier = Classifier(client)
        self.calendar = CalendarChecker()
        self.drafter = ReplyDrafter(client)
        self.rescheduler = Rescheduler()
    def run(self, emails: list[dict[str, Any]], meetings: list[dict[str, Any]], date: str = "2026-12-08") -> dict[str, Any]:
        start = time.time()
        log("Orchestrator started")
        classified = self.classifier.classify_all(emails)
        counts: dict[str, int] = {}
        for c in classified:
            category = c.get("category")
            if isinstance(category, str):
                counts[category] = counts.get(category, 0) + 1
        log(f"Classifier: {counts}")
        cal = self.calendar.run(meetings, date)
        log(f"CalendarChecker: clashes={len(cal['clashes'])} free_slots={len(cal['free_slots'])}")
        drafts = self.drafter.draft_all(classified)
        log(f"ReplyDrafter: drafts={len(drafts)}")
        reschedules = self.rescheduler.suggest_all(cal["clashes"], meetings)
        summary = f"{counts.get('Urgent',0)} urgent, {counts.get('Reply Needed',0)} need reply, {len(cal['clashes'])} clash(es)"
        log(f"Orchestrator done - summary='{summary}'")
        return {"classified": classified, "counts": counts, "calendar": cal, "drafts": drafts, "reschedules": reschedules, "summary": summary, "elapsed": round(time.time()-start,1)}

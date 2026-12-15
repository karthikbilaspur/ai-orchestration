import time, concurrent.futures
from typing import Any, Callable, cast
from agents.intent_agent import IntentAgent
from agents.policy_checker import PolicyChecker
from agents.sentiment_agent import SentimentAgent
from agents.reply_drafter import ReplyDrafter
from utils.rules import should_escalate as _should_escalate  # type: ignore[reportUnknownVariableType]
from utils.logger import log

should_escalate: Callable[[str, int, str, str], tuple[bool, list[str]]] = cast(
    Callable[[str, int, str, str], tuple[bool, list[str]]], _should_escalate
)

class SupportOrchestrator:
    def __init__(self, client: Any | None = None, policy_text: str = ""):
        self.intent = IntentAgent(client)
        self.policy = PolicyChecker(client, policy_text)
        self.sentiment = SentimentAgent()
        self.drafter = ReplyDrafter(client)
    def run(self, order: dict[str, Any]) -> dict[str, Any]:
        start = time.time()
        message = order.get("message","")
        log(f"Orchestrator started - msg='{message[:60]}'")
        intent = self.intent.run(message)
        log(f"Intent: {intent['intent']}")
        intent_name = cast(str, intent["intent"])
        with concurrent.futures.ThreadPoolExecutor(
            max_workers=2,
            thread_name_prefix="",
            initializer=None,
            initargs=(),
        ) as ex:
            policy_run = cast(Callable[[str, dict[str, Any]], dict[str, Any]], getattr(self.policy, "run"))
            sentiment_run = cast(Callable[[str], dict[str, Any]], getattr(self.sentiment, "run"))
            f1 = ex.submit(policy_run, intent_name, order)
            f2 = ex.submit(sentiment_run, message)
            policy, sent = f1.result(), f2.result()
        log(f"Policy: {policy['verdict']} | Sentiment: {sent['sentiment']}")
        amount = order.get("amount", 0)
        escalate, reasons = should_escalate(
            intent_name,
            cast(int, amount),
            cast(str, sent["sentiment"]),
            cast(str, policy["verdict"]),
        )
        if escalate:
            log(f"Verdict: ESCALATE - {reasons}")
            draft = {"draft": f"ESCALATED TO HUMAN MANAGER. Reasons: {'; '.join(reasons)}. Do NOT auto-reply."}
            verdict = "ESCALATE"
        else:
            drafter_run = cast(
                Callable[[str, dict[str, Any], str, dict[str, Any]], dict[str, Any]],
                getattr(self.drafter, "run"),
            )
            draft: dict[str, Any] = drafter_run(
                intent_name,
                policy,
                cast(str, sent["sentiment"]),
                order,
            )
            verdict = "DRAFT REPLY"
            log(f"Verdict: {verdict}")
        return {"intent": intent, "policy": policy, "sentiment": sent, "escalate": escalate, "escalate_reasons": reasons, "verdict": verdict, "draft": draft, "elapsed": round(time.time()-start,1)}

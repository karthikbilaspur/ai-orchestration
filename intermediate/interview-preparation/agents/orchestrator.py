from typing import Any, cast

from agents.question_generator import QuestionGenerator
from agents.evaluator import Evaluator
from agents.improver import Improver
from utils.scorer import AverageReport, average_report
from utils.logger import log
class InterviewOrchestrator:
    def __init__(self, client: Any | None = None):
        self.qg = QuestionGenerator(client)
        self.ev = Evaluator(client)
        self.imp = Improver(client)
        self.results: list[dict[str, Any]] = []
    def generate(self, jd: str, resume: str) -> list[dict[str, Any]]:
        qs = cast(list[dict[str, Any]], self.qg.run(jd, resume))
        log(f"QuestionGenerator done - questions={len(qs)}")
        return qs
    def answer_one(self, question: dict[str, Any], answer: str) -> dict[str, Any]:
        log(f"User answered Q{question['id']} - len={len(answer)}")
        ev = cast(dict[str, Any], self.ev.run(question["question"], answer))
        imp = cast(dict[str, Any], self.imp.run(question["question"], answer))
        result: dict[str, Any] = {"question": question, "answer": answer, "scores": ev["scores"], "feedback": ev["feedback"], "improved": imp["improved"]}
        self.results.append(result)
        log(f"Evaluator done - Total={ev['scores']['total']}/30")
        return result
    def final_report(self) -> AverageReport:
        report = average_report(cast(Any, self.results))
        log(f"Final Report - avg={report.get('total_avg')} weakest={report.get('weakest')}")
        return report

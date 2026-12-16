import time
from typing import Any, Protocol, cast
from agents.scanner import Scanner
from agents.mapper import Mapper
from agents.explainer import Explainer
from agents.qa_agent import QAAgent
from utils.logger import log


class ScannerRunner(Protocol):
    def run(self, path: str) -> dict[str, Any]: ...


class QARunner(Protocol):
    def run(self, question: str) -> dict[str, Any]: ...


class CodebaseOrchestrator:
    def __init__(self, client: Any = None):
        self.scanner: ScannerRunner = Scanner()
        self.mapper = Mapper()
        self.explainer = Explainer(client)
    def run(self, path: str) -> dict[str, Any]:
        start = time.time()
        log(f"Orchestrator started - path='{path}'")
        scanned: dict[str, Any] = self.scanner.run(path)
        log(f"Scanner done - files={scanned['file_count']} lines={scanned['total_lines']}")
        mapped = self.mapper.run(cast(Any, scanned))
        explained = self.explainer.run(cast(Any, scanned), mapped)
        self.scanned = scanned
        return {"scanned": scanned, "mapped": mapped, "explained": explained, "elapsed": round(time.time()-start,1)}
    def ask(self, question: str) -> dict[str, Any]:
        if not hasattr(self, "scanned"): return {"found": False, "answer": "Scan a repo first."}
        qa: QARunner = cast(QARunner, QAAgent(self.scanned))
        return qa.run(question)

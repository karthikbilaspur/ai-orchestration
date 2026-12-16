from typing import Optional, TypedDict

from agents.llm_client import LLMClient
from agents.prompts import EXPLAINER_SYSTEM


class ScannedFile(TypedDict):
    name: str
    code: str
    lines: int


class ScannedRepository(TypedDict):
    files: list[ScannedFile]
    file_count: int
    total_lines: int


class MappedRepository(TypedDict):
    imports: dict[str, list[str]]
    entry: str


class FileExplanation(TypedDict):
    file: str
    explanation: str


class ExplainerResult(TypedDict):
    explanations: list[FileExplanation]
    summary: str


class Explainer:
    def __init__(self, client: Optional[LLMClient] = None):
        self.client: LLMClient = client or LLMClient()

    def run(self, scanned: ScannedRepository, mapped: MappedRepository) -> ExplainerResult:
        explanations: list[FileExplanation] = []
        for f in scanned["files"]:
            if self.client.demo:
                # Rule-based: first function / first line
                first = f["code"].splitlines()[0][:80] if f["code"].splitlines() else "Empty file"
                exp = f"{f['name']} ({f['lines']} lines) - Imports: {mapped['imports'].get(f['name'], [])}. Starts with: {first}"
            else:
                exp = self.client.complete(EXPLAINER_SYSTEM, f["code"][:2000])
            explanations.append({"file": f["name"], "explanation": exp})
        summary = f"This repo has {scanned['file_count']} files, {scanned['total_lines']} lines. Entry point is {mapped['entry']}. Run with: python {mapped['entry']}"
        return {"explanations": explanations, "summary": summary}

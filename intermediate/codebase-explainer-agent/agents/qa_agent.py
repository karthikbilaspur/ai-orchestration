import re
from typing import Any, cast, TypedDict

from utils.code_parser import extract_functions


class FunctionDetails(TypedDict):
    name: str
    line: int
    code: str


class QAAgent:
    def __init__(self, scanned: dict[str, Any]):
        self.scanned = scanned
    def run(self, question: str) -> dict[str, Any]:
        q = question.lower()
        # Extract keyword: "where is X?" -> X
        m = re.search(r"where is\s+(\w+)", q)
        keyword = m.group(1) if m else None
        if not keyword:
            # Fallback: search any word in question that appears as function
            for f in self.scanned["files"]:
                for fn in cast(list[FunctionDetails], extract_functions(f["code"])):
                    if fn["name"].lower() in q:
                        return {"found": True, "file": f["name"], "line": fn["line"], "snippet": fn["code"], "answer": f"Found in {f['name']}:{fn['line']} - {fn['code']}"}
            return {"found": False, "answer": "Not Found in this repo."}
        for f in self.scanned["files"]:
            for fn in cast(list[FunctionDetails], extract_functions(f["code"])):
                if fn["name"].lower() == keyword:
                    return {"found": True, "file": f["name"], "line": fn["line"], "snippet": fn["code"], "answer": f"Found in {f['name']}:{fn['line']} - {fn['code']}"}
            # Also search code text
            for i, line in enumerate(f["code"].splitlines(), 1):
                if keyword in line.lower():
                    return {"found": True, "file": f["name"], "line": i, "snippet": line.strip(), "answer": f"Found in {f['name']}:{i} - {line.strip()}"}
        return {"found": False, "answer": f"Not Found - '{keyword}' not in this repo."}

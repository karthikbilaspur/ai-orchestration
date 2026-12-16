from typing import TypedDict

from utils.code_parser import extract_imports as _extract_imports


def extract_imports(code: str) -> list[str]:
    return _extract_imports(code)


class ScannedFile(TypedDict):
    name: str
    code: str


class ScannedCodebase(TypedDict):
    files: list[ScannedFile]


class MapperResult(TypedDict):
    imports: dict[str, list[str]]
    entry: str
    architecture: str


class Mapper:
    def run(self, scanned: ScannedCodebase) -> MapperResult:
        imports_map: dict[str, list[str]] = {}
        for f in scanned["files"]:
            imports_map[f["name"]] = extract_imports(f["code"])
        entry = "app.py" if any(f["name"]=="app.py" for f in scanned["files"]) else (scanned["files"][0]["name"] if scanned["files"] else "None")
        architecture = f"Entry: {entry} -> Imports: {imports_map}"
        return {"imports": imports_map, "entry": entry, "architecture": architecture}

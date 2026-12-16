import re
def extract_imports(code: str) -> list[str]:
    imports: list[str] = []
    for m in re.finditer(r"^(?:from\s+([\w\.]+)\s+import|import\s+([\w\.]+))", code, re.M):
        imports.append(m.group(1) or m.group(2))
    return imports
def extract_functions(code: str) -> list[dict[str, str | int]]:
    out: list[dict[str, str | int]] = []
    for i, line in enumerate(code.splitlines(), 1):
        m = re.match(r"\s*def\s+(\w+)\s*\(", line)
        if m:
            out.append({"name": m.group(1), "line": i, "code": line.strip()})
    return out
def extract_classes(code: str) -> list[dict[str, str | int]]:
    out: list[dict[str, str | int]] = []
    for i, line in enumerate(code.splitlines(), 1):
        m = re.match(r"\s*class\s+(\w+)", line)
        if m:
            out.append({"name": m.group(1), "line": i})
    return out

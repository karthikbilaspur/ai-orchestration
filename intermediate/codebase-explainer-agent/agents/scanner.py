import pathlib
IGNORE = {"__pycache__", ".git", "venv", ".venv", "node_modules", ".idea"}
EXTS = {".py", ".js", ".ts", ".md", ".txt", ".json"}
class Scanner:
    def run(self, path: str) -> dict[str, object]:
        p = pathlib.Path(path)
        files: list[pathlib.Path] = []
        if p.is_file():
            files = [p]
        else:
            for f in p.rglob("*"):
                if f.is_file() and f.suffix in EXTS and not any(part in IGNORE for part in f.parts):
                    files.append(f)
        out: list[dict[str, object]] = []
        total_lines = 0
        for f in sorted(files):
            try: text = f.read_text(encoding="utf-8", errors="ignore")
            except Exception: text = ""
            lines = text.splitlines()
            total_lines += len(lines)
            out.append({"path": str(f), "name": f.name, "lines": len(lines), "code": text})
        return {"files": out, "file_count": len(out), "total_lines": total_lines}

from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent.parent / "log.txt"

def log(message: str) -> None:
    line = f"[{datetime.now().isoformat(timespec='seconds')}] INFO - {message}"
    print(line)
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")

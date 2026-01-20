# utils/kb_loader.py
from pathlib import Path

KB_PATH = Path(__file__).parent.parent / "knowledgebase.txt"

def load_kb() -> str:
    if not KB_PATH.exists():
        raise FileNotFoundError("knowledgebase.txt not found")
    return KB_PATH.read_text(encoding="utf-8")

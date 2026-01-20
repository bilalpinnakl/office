# utils/kb_parser.py
import re

def extract_category(kb_text: str, category: str) -> str | None:
    category = category.upper().strip()

    pattern = rf"## CATEGORY:\s*{category}[\s\S]*?(?=## CATEGORY:|$)"
    match = re.search(pattern, kb_text, re.IGNORECASE)

    return match.group(0).strip() if match else None

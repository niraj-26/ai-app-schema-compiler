import json
import re


def parse_json_safe(raw: str) -> dict:
    # Markdown backticks remove karo agar hain
    cleaned = re.sub(r"```json|```", "", raw).strip()

    # Pehle { ya [ tak jump karo
    match = re.search(r"[\[{]", cleaned)
    if match:
        cleaned = cleaned[match.start():]

    return json.loads(cleaned)
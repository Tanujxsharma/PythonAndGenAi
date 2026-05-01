import re


def clean_csv_text(text):
    parts = []
    for field in text.split(","):
        cleaned = re.sub(r"[^A-Za-z0-9 ]+", "", field).strip()
        if cleaned:
            parts.append(cleaned)
    return ", ".join(parts)


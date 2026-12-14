"""Entry for the make.fun contest: Bitcoin Next Friday: One Number, One Reason."""

import os

SENTENCE = "Bitcoin closes next Friday at $48,400 — a $47,440 double bottom and thin December books let one spot-ETF inflow day squeeze shorts back through $48,288."
MAX_CHARS = 199


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "$48,400" not in text:
        raise ValueError("entry must state the $48,400 target price")
    return text


def main():
    entry = validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()

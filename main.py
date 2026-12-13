"""One-line entry: Bitcoin next Friday, one number and one reason."""

import os

SENTENCE = (
    "Bitcoin closes next Friday at $49,850 — ETF inflows returning after a "
    "six-week outflow streak meet thin December liquidity above $48,288, "
    "forcing short covering into the weekend."
)
MAX_CHARS = 199
REQUIRED_MARKERS = ("$49,850", "next Friday")


def validate(text):
    """Raise ValueError unless text is a valid single-line entry."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"entry is missing required marker: {marker!r}")
    return text


def output_path():
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    validate(SENTENCE)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()

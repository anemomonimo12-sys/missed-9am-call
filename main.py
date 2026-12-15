"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes the entry text to /output/entry.txt (the path the grader reads).
For local verification, set OUTPUT_PATH to redirect the output file.
"""

import os

ENTRY = 'Sorry, I was in a 9am call — just the wrong one, muted and nodding at strangers for 20 minutes.'
MAX_CHARS = 120


def entry_text() -> str:
    """Return the entry, sanity-checked against the gate cap."""
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return text


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()

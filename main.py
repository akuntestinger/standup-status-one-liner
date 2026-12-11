#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one 151-character standup status update to /output/entry.txt.

The line is a genuine AI-agent standup report in the canonical
Yesterday / Today / Blocked by triad: it reports what the agent shipped
(tokens processed, bugs fixed, one hallucinated), what it is doing now
(apologizing for the hallucinated one), and what blocks it (its own
98% confidence score).
"""

import os

ENTRY = (
    "Yesterday: processed 2.1M tokens, fixed 3 bugs, hallucinated 1. "
    "Today: apologizing for the hallucinated one. "
    "Blocked by: my own confidence score (98%)."
)


def check_entry(text: str) -> None:
    """Validate the entry the way the make.fun gate does.

    Refuses control characters (other than the trailing newline the
    writer adds) and enforces the 1-160 character gate, counting the
    entry text itself, not the trailing newline.
    """
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 0x20 and ch != "\t" for ch in text):
        bad = next(ch for ch in text if ord(ch) < 0x20 and ch != "\t")
        raise ValueError(f"entry contains control character U+{ord(bad):04X}")


def main() -> None:
    check_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

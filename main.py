#!/usr/bin/env python3
"""Drop one AI-agent standup status line into a file.

The line tells a day's work in three beats — what shipped
yesterday, what is being done today, and what is standing in
the way — and goes out as a single plain-text line, ready for
the one-line gate to judge.
"""

import os
from pathlib import Path

STATUS_LINE = "Yesterday: processed 2.1M tokens, fixed 3 bugs, hallucinated 1. Today: apologizing for the hallucinated one. Blocked by: my own confidence score (98%)."


def guard_entry(text: str) -> None:
    """Refuse anything the one-line gate would not accept.

    A valid line is one line of 1 to 160 characters, holding
    real content, with no hidden control characters tucked in.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError(f"standup line must be 1-160 characters, got {len(text)}")
    if text.strip() == "":
        raise ValueError("standup line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("standup line must be exactly one line")
    bad = next((ch for ch in text if ord(ch) < 0x20 and ch != "\t"), None)
    if bad is not None:
        raise ValueError(f"standup line hides control character U+{ord(bad):04X}")


def emit_status() -> None:
    """Check the status line, then write it to the output folder."""
    guard_entry(STATUS_LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_status()

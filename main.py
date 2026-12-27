#!/usr/bin/env python3
"""Monday Ate My Alarm: one funny one-line excuse (<=160 chars)."""

import os
from pathlib import Path

# Three Monday disasters in parallel, each with its own verb, then the
# punchline: the day was already lost before the shoes even turned up.
EXCUSE = (
    "My alarm betrayed me, my keys entered witness protection inside "
    "the couch, and my patience resigned by text \u2014 Monday won "
    "before I found my shoes."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Return text if it is exactly one non-empty line within the limit."""
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text


def output_path() -> Path:
    """Entry goes to $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    return directory / "entry.txt"


def main() -> None:
    excuse = validate(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()

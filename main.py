#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — a make.fun entry.

Grandma hid twenty dollars in a coat pocket; washing the coat
turns a gift into a money-laundering joke. One hundred and
seventeen characters, under the 120 cap.
"""

import os
from pathlib import Path

ENTRY = (
    "Honey, I hid $20 in your coat. If you've already washed it, "
    "congratulations — you're laundering money. Love, Grandma"
)
CHAR_LIMIT = 120


def validate(text: str) -> str:
    """Hold the text to the bounty cap before writing it out."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one clean line")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry must be 1-{CHAR_LIMIT} characters")
    return text


def main() -> None:
    # The harness points MAKEFUN_OUTPUT_DIR at its sandbox output.
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

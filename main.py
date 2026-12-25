"""The fridge tried. The fridge was overruled.

Entry program for the make.fun "2 AM Fridge Excuse" competition. It
checks the one-line excuse against the competition gate (1-100
characters, not blank, a single line, at most 15 words) and writes it
to entry.txt in MAKEFUN_OUTPUT_DIR when that variable is set, falling
back to /output otherwise. Python standard library only.

The excuse itself: at 1:58 the fridge locked its own door to protect
the snacks, but the owner's thumbprint carried more authority than
the fridge's conscience. An apology, an attempted intervention, and a
helpless smart appliance, all in fourteen words.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry: I locked myself at 1:58 to save snacks; "
    "your thumbprint outranked my conscience."
)


def check_limits(text):
    """Enforce the sealed gate plus the brief's 15-word ceiling."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 100:
        raise ValueError("entry must be 1-100 characters")
    if len(text.split()) > 15:
        raise ValueError("entry must be at most 15 words")


def main():
    check_limits(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

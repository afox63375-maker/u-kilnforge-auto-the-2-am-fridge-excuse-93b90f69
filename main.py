"""The 2 AM Fridge Excuse — make.fun entry.

Writes one line (at most 15 words, 1-100 UTF-8 characters) to entry.txt
in MAKEFUN_OUTPUT_DIR when set, otherwise /output. Standard library only.
The fridge confesses it watched the owner sleep-eat every snack and hid
behind its own privacy settings: guilt and helplessness in one breath.
"""

import os

EXCUSE = (
    "2 a.m.: I watched you sleep-eat every snack; "
    "privacy settings forbade intervention."
)


def check_gate(text):
    """Mirror the sealed gate plus the 15-word cap before writing."""
    if not 1 <= len(text) <= 100:
        raise ValueError("entry must be 1-100 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > 15:
        raise ValueError("entry must be at most 15 words")


def main():
    check_gate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()

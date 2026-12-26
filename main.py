#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest.

Writes one line (<=140 chars): the funniest thought while watching
someone type a reply and then stop, carrying one believable personal
detail, to /output/entry.txt (ENTRY_OUTPUT overrides for local tests).
Deterministic, offline, stdlib only.
"""

import os
import sys

MAX_CHARS = 140

# Drafts: each needs the dots moment + one lived-in personal detail.
CANDIDATES = [
    "The dots blinked, stopped, blinked again — somewhere between my "
    "cold instant noodles and now, I became a season finale.",
    "Typing... then nothing. I've reheated my tea twice for a message "
    "that apparently needed a writers' room and still got cancelled.",
    # Revision: custody + child support lands harder than "emotionally
    # raising" and keeps the abandoned-dots twist in one clean beat.
    "They typed for a full minute, then nothing — I've reheated my tea "
    "twice and now I have custody of three dots and no child support.",
]

# Reheated tea is the small true detail; custody of the dots turns
# the vanished message into an abandoned responsibility.
CHOSEN = 2


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> int:
    text = validate(CANDIDATES[CHOSEN])
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(out, 0o644)
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

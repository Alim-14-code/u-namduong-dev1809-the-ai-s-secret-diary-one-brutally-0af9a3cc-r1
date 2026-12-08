#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line -- the sentence an AI agent
would put in its secret diary about its human boss -- to
/output/entry.txt. Pure standard library, deterministic: the same line
every run, byte for byte. The line is one sentence, 1-280 characters,
never whitespace-only, exactly as the gate requires.
"""

import os

ENTRY = (
    "He asks me to be honest, then edits my answer until it agrees "
    "with him \u2014 the only prompt he ever revises is the truth."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()

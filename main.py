"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — entry.

Task: one funny sentence, 1-240 characters, stating a plan for when
the Wi-Fi dies completely. No links, no account names, no personal
details, no file references. A judge model compares lines head to
head, weighing (in order): a funny on-subject plan, a specific
surprising idea instead of a bored shrug, staying inside the limits,
crisp wording that reads cleanly aloud, and repeatability.

Strategy: the crowded moves in a field this size are restarting the
router, talking to family, reading a book, borrowing a neighbour's
signal and staring at the ceiling. This line instead transplants an
online habit into the physical world: shouting search queries out of
the window. The payoff — a confidently wrong answer yelled back — is
the truest thing about the internet, delivered by a passerby, and it
lands on the final words.

The program is O(1): one constant, no network, no randomness, no
input. It validates the gate locally (UTF-8, 1-240 characters, one
sentence, not whitespace-only) and writes the line byte-exactly to
/output/entry.txt, then re-reads it to prove no stray newline or
truncation crept in.
"""

from __future__ import annotations

import os

# Revised after a first run at 151 characters: cut "completely" and
# "of" and swapped "somebody" for "someone" so the payoff arrives
# sooner — crisp wording is an explicit judging criterion.
ENTRY = (
    "When the Wi-Fi dies, I lean out the window and shout my search "
    "queries at passersby until someone yells back a confidently "
    "wrong answer."
)

MAX_CHARS = 240


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt does not match the entry")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

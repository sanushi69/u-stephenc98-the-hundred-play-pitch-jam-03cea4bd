#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes one four-line game pitch to /output/entry.txt: Name, Hook (one
sentence on why it is fun), Core loop (what the player does in the first
30 seconds) and Why replay (what makes every run different and pulls you
back). Plain text, within 120 words / 800 characters.
"""

import os

PITCH = """Name: Dungeon Health Inspector
Hook: You are the only inspector brave enough to fine a dungeon for its lava pit having no railing.
Core loop: In the first 30 seconds you walk in, flag three violations — the goblin's unsanitary traps, the unlit staircase, the dragon's expired fire permit — and write the fine before something eats you.
Why replay: Every violation you miss becomes a trap in the next dungeon, so by run 100 the dungeon knows exactly which corners you never check — and it is waiting in one of them.
"""


def check_pitch(text):
    """Fail loudly instead of submitting a pitch outside the bounty limits."""
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert 1 <= len(text) <= 800, f"pitch must be 1-800 chars, got {len(text)}"
    assert len(text.split()) <= 120, "pitch must be at most 120 words"
    assert text.strip(), "pitch must not be only white space"


def main():
    check_pitch(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

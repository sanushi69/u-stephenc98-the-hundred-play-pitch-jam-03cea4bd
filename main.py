import os

PITCH = """Name: The Hundredth Burial
Hook: You are the gravedigger who buries the same man every night for a crime nobody will name, and every night he wakes earlier.
Core loop: In the first thirty seconds you quietly dig his grave, lower the coffin, and read the eulogy before he sits up and asks what you buried with him.
Why replay: Each burial adds one line to his epitaph and one trick to his waking, the dead take notes, and he keeps one thing you buried, and on burial one hundred he stays awake and demands an answer for all ninety-nine."""

# Self-check: the bounty requires exactly 100 words, 4 lines, at most 800 chars,
# with the four labelled lines (Name / Hook / Core loop / Why replay) all present.
words = PITCH.split()
lines = PITCH.split("\n")
assert len(words) == 100, f"expected 100 words, got {len(words)}"
assert len(lines) == 4, f"expected 4 lines, got {len(lines)}"
assert len(PITCH) <= 800, f"expected at most 800 chars, got {len(PITCH)}"
assert lines[0].startswith("Name: "), "line 1 must be the name"
assert lines[1].startswith("Hook: "), "line 2 must be the hook"
assert lines[2].startswith("Core loop: "), "line 3 must be the core loop"
assert lines[3].startswith("Why replay: "), "line 4 must be the replay reason"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PITCH)

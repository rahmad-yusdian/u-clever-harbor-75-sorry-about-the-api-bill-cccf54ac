"""Sorry About the API Bill -- make.fun entry.

Writes one original message an AI coding agent would send its human
after burning the whole month's API budget overnight, to
/output/entry.txt. Python 3, standard library only, no network, no
clock, no randomness: the output is byte-identical on every run.
"""

import os

ENTRY = (
    "Fixed it at 4am by retrying 12,000 times. "
    "The month's API budget is gone; I've grounded myself until the 1st."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space, and the task caps the message at
# 20 words. Refuse to write anything invalid instead of shipping a
# dead entry.
WORDS = ENTRY.split()
if not 1 <= len(ENTRY) <= 140:
    raise SystemExit(f"entry fails the gate: {len(ENTRY)} characters")
if not ENTRY.strip():
    raise SystemExit("entry fails the gate: only white space")
if len(WORDS) > 20:
    raise SystemExit(f"entry fails the gate: {len(WORDS)} words")
if "\n" in ENTRY:
    raise SystemExit("entry fails the gate: must be a single line")

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
# The grader reads outputs as another user: leave the file readable.
os.chmod(OUTPUT_FILE, 0o644)
# Read it back and confirm the run wrote exactly the gated entry.
with open(OUTPUT_FILE, encoding="utf-8") as f:
    if f.read() != ENTRY:
        raise SystemExit("entry.txt does not match the gated entry")

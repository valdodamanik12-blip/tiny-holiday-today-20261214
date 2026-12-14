#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — one holiday, at most 140 characters.

Candidates drafted for this entry (name + one doable way to celebrate):
  1. Unsent-Text Day — send the kind message composed in your head.
  2. Houseplant Confession Day — whisper a secret, water, swear silence.
  3. Orphan Sock Reunion Day — pair a lonely sock, wear the mismatch.
  4. Second-Chance Leftovers Day — plate yesterday's dinner fancy.
  5. Almost-Finished Notebook Day — one honest sentence, then close it.

The winner is picked for charm + originality first, then a crisp name
and a celebration anyone can actually do today, with no filler.
"""
import os

CANDIDATES = [
    "Unsent-Text Day: finally send the kind message you've been composing "
    "in your head all week — no editing, just warmth.",
    "Houseplant Confession Day: whisper one secret to your plant, water "
    "it well, and swear it to lifelong silence.",
    "Orphan Sock Reunion Day: pair one lonely sock with its closest "
    "match and wear the mismatched couple proudly.",
    "Second-Chance Leftovers Day: plate yesterday's dinner like a "
    "tasting menu and toast the cook you were yesterday.",
    "Almost-Finished Notebook Day: write one honest sentence on the "
    "last page of an old notebook, then finally close it.",
]

# Final pick: Houseplant Confession Day — the joke lands in one read,
# the name sticks, and the ritual (whisper, water, swear silence) is
# something anyone with a plant can do today in under a minute.
ENTRY = (
    "Houseplant Confession Day: whisper your plant one secret, give it "
    "a good drink, and swear it to lifelong silence."
)


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

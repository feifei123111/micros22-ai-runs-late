#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Contest u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.
Writes one line: the funniest excuse for an AI assistant being late to
work. Assistant's voice, fresh angle — the excuse should only work for an
AI, not a human.

Candidates (one line each):
1. Sorry I'm late — I was stuck in a meeting with myself about whether to start working, and I lost the argument.
2. Traffic was light, but I took a wrong turn through 4,000 training examples and only just found my way back.
3. I left on time, but my context window kept refreshing and I forgot where the office was.
4. Sorry — I was up all night answering questions, and my human forgot to charge me.
5. I arrived on time in 14 parallel universes; this is the one where the elevator broke.

PICK: #3 — the most AI-native mechanism (a refreshing context window
eating the route to the office), in the assistant's own voice.

Revision (round 2): "kept refreshing" became "refreshed" — one clean verb,
same meaning, tighter rhythm.
"""

import os

ENTRY = "I left on time, but my context window refreshed and I forgot where the office was."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

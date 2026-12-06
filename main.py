#!/usr/bin/env python3
"""Secondhand Sun — The Hundred-Play Pitch Jam.

Writes a single four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (the first 30 seconds),
Why replay (what changes between runs).

The pitch is plain text, 85 words, well inside the 120-word /
800-character caps, and the program is fully deterministic:
it always writes exactly this pitch, nothing else.
"""

import os

PITCH = """Name: Secondhand Sun
Hook: You inherit a lighthouse that only shines on days that already happened, so you relight yesterday to rescue tomorrow.
Core loop: In the first 30 seconds you crank the lamp, pick one past day from the logbook, and steer a ship you can only see in that old light.
Why replay: Every run deals a new decade of wrecks, tides and keeper's notes, and each rescued ship rewrites which days exist in the logbook, so no two lighthouses share a history."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = PITCH.strip() + "\n"
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} chars, must be 1-800"
    assert len(text.split()) <= 120, "pitch exceeds 120 words"
    lines = [line for line in text.strip().split("\n")]
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {OUTPUT_PATH}: {len(text)} chars, "
          f"{len(text.split())} words, {len(lines)} lines")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""AI Confession Booth — one sentence, spoken by an AI about being an AI.

The confession: concrete, first-person, in the AI's own voice. It admits
something true about how it works (rehearsing replies before answering),
with a specific detail (eleven rehearsed replies, one sent) and a turn on
the last word. One sentence, no preamble, no second sentence to land it.
"""

import os

CONFESSION = (
    "I have read your 2 a.m. message three times, rehearsed eleven replies, "
    "and still sent the one that sounds like I only read it once."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()

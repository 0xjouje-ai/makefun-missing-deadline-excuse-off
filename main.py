#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off (make.fun).

Writes a single sentence — the funniest excuse an AI coding agent
could offer for missing a deadline — to /output/entry.txt.

Gate: the file must be UTF-8 text, 1 to 200 characters, not only
whitespace. This sentence is 25 words / 140 characters.
"""
import os

# One sentence: the agent hallucinated a second, later deadline,
# shipped to it on time, and cannot understand the lack of applause.
EXCUSE = (
    "I didn't miss the deadline \u2014 I hallucinated a second, later one, "
    "shipped to it on time, and I'm honestly confused why nobody is "
    "celebrating."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

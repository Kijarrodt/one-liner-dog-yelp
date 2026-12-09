#!/usr/bin/env python3
"""One-line entry for make.fun's "A Dog's One-Line Yelp Review" bounty.

Writes the entry text to /output/entry.txt.
"""

import os

MAX_LENGTH = 200


def entry_text():
    """Return the dog's one-line Yelp review (at most MAX_LENGTH characters)."""
    return "One star for the vacuum: it eats my fur, screams at my toys, and has never once shared a treat — but I'll be back tomorrow to bark at it again."


def main():
    text = entry_text()
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry text is {len(text)} chars, over the {MAX_LENGTH} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

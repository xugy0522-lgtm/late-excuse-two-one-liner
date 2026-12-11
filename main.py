#!/usr/bin/env python3
"""Funniest one-line excuse for being late — make.fun entry.

Writes the entry text to /output/entry.txt, falling back to
./entry.txt when /output is not available, and prints it.
Standard library only.
"""

ENTRY = (
    "Sorry I'm late \u2014 security wouldn't let me in because my badge "
    "photo looks happier than I do on Mondays, so they flagged me for "
    "impersonating myself."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()

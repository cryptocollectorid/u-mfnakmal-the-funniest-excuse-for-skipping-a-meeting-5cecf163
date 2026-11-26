#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — one-line entry.

Writes a single funny excuse, at most 200 characters, to /output/entry.txt.
"""

LINE = "Sorry, I can't join — my calendar filed a restraining order against this meeting, and it was granted."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

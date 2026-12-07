#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse for breaking production to
/output/entry.txt (1-180 chars, one line).
"""

import os

EXCUSE = (
    "The cron job that cleans up old sessions got ambitious and deleted "
    "the database instead. It has been promoted to read-only."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == EXCUSE.strip(), "entry must have no stray whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

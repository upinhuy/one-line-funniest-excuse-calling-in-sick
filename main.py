#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single one-line sick-day excuse to /output/entry.txt.
The excuse is a fixed, hand-written line: no network, no randomness,
no external data. It must be 1-160 characters, a single line, and
actually an excuse for calling in sick to work.
"""

import os

ENTRY = (
    "I can't come in today \u2014 my immune system unionized overnight "
    "and went on strike, and I refuse to cross my own picket line."
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

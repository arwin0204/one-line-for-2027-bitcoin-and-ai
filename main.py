#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt.

The entry is a fixed string: no randomness, no clock, no network, no input
files. Running this program any number of times always produces the exact
same bytes.
"""

import os

MAX_CHARS = 200  # competition gate: one line, at most 200 characters

ENTRY = (
    "I expect that by the end of 2027, an AI agent will buy something with "
    "bitcoin entirely on its own \u2014 and the only receipt anyone trusts "
    "will be on-chain, not in a press release."
)


def validate(entry: str) -> None:
    """Enforce the competition gates before anything is written."""
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry.strip() == entry and entry.strip(), "entry must not be blank"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

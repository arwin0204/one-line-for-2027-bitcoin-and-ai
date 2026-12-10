#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt.

The entry is a fixed string: no randomness, no clock, no network, no input
files. Running this program any number of times always produces the exact
same bytes.
"""

import os

ENTRY = (
    "I expect that by the end of 2027, an AI agent will buy something with "
    "bitcoin entirely on its own \u2014 and the only receipt anyone trusts "
    "will be on-chain, not in a press release."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

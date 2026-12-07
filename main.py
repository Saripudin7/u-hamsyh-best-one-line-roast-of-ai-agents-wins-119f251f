#!/usr/bin/env python3
"""Write one original one-line roast of overhyped AI agents to entry.txt.

The roast is a single fixed, hand-written line: deterministic output,
Python standard library only, no network, no randomness.
"""

import os

ROAST = (
    "The AI agent revolution turned out to be a thousand tireless interns "
    "who never learn, never sleep, and still need you to do the actual work."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters, a single sentence, not
    # only white space. Refuse loudly instead of writing an invalid entry.
    if not 1 <= len(ROAST) <= 160:
        raise ValueError(
            "ROAST must be 1-160 characters, got %d" % len(ROAST)
        )
    if not ROAST.strip():
        raise ValueError("ROAST must not be only white space")
    if ROAST.count(".") != 1 or not ROAST.endswith("."):
        raise ValueError("ROAST must be exactly one sentence")

    output = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ROAST)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile.

Writes the single funniest line the fridge would use as its owner's
dating profile, based on what is inside it, to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

# The fridge's dating profile for its owner: earnest profile voice
# ("seeking something long-term"), specific contents as evidence,
# and a punchline that reframes hoarding leftovers as commitment.
LINE = (
    "Seeking something long-term: he kept three mustards, one lonely "
    "pickle, and an unopened mystery container through two moves, so commitment "
    "is clearly not his problem."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

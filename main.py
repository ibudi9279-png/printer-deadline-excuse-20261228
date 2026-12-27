#!/usr/bin/env python3
"""Printer's one-line excuse for eating the deadline.

Candidate selection (12 drafted, scored in build-log.md against the winner
pattern: exact owner quote + witness-only proof + exact time + named second
actor + already-moved consequence + short close). The first draft (47 pages
duplex, Priya presenting page 8 twice) passed the gate at 119 bytes but its
consequence was fixable embarrassment. The final line merges the overheard
secret of candidate 9, the resignation stake of 11 and the already-signed
consequence of 5: irreversible, already moved, four-word close.
"""
import os
import sys

ENTRY = (
    'You whispered "don\'t tell Lena yet" at 8:57 over your resignation, '
    "so I ate page 1 and gave her page 2—she's already signed it."
)


def main() -> int:
    # Gate guard: UTF-8 text, 1-180 characters, not only whitespace, one
    # line, and no leading/trailing whitespace that could shift the entry.
    if (
        not ENTRY.strip()
        or ENTRY != ENTRY.strip()
        or "\n" in ENTRY
        or "\r" in ENTRY
        or not (1 <= len(ENTRY) <= 180)
    ):
        print(
            f"entry violates gate: {len(ENTRY)} chars, must be one line "
            "of 1-180 chars with no surrounding whitespace",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Sell a Comb to a Bald Man in One Line.

Writes one sales line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when run locally for testing).

The line sells a life jacket to a shark: the product and the buyer are
an unexpected pair, played dead straight as a real offer with a price,
specs and a free-alteration nudge, and the laugh lands in the last
words, when the shark floats like the tourists it keeps eating.
"""

import os
from pathlib import Path

ENTRY = (
    "Shark life jacket, $29.99 \u2014 50-newton buoyancy, shark-proof "
    "stitching, free fin-hole alterations, and at Bondi you can finally "
    "float on your back like the tourists you keep eating."
)


def main() -> int:
    # Self-check the gate before writing: 1-199 chars, not only whitespace.
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise SystemExit(f"entry fails the gate: {len(ENTRY)} chars")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

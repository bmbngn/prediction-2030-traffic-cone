#!/usr/bin/env python3
"""Funniest 2030 prediction in one line: helpful machines, one loyal car.

Rejected stock angles: robot baristas (named in the brief itself, so
the field will be full of them), flying cars still stuck in traffic,
AI doing homework, phones reading minds, Mars rent. Each is either
the example the sponsor already gave or a decade-old cartoon.

Chosen line stacks three plausible 2030 headlines in one breath --
a fridge that reorders milk before it runs out, a watch that books
the dentist -- then turns on the third: the self-driving car is
polite to the same traffic cone every Tuesday. The first two beats
earn believability (both are shipping in primitive form today), the
third earns the laugh, and "every Tuesday" makes it a routine the
reader can picture rather than a gadget list. Wholesome, all ages,
no brands, headline-shaped.

Audit: one line, checked in code against the 160-character gate.
Three clauses is the maximum that still reads at headline speed;
a fourth device would turn the turn into a catalogue.
"""

import sys

ENTRY = (
    "2030: my fridge orders milk before I run out, my watch books "
    "the dentist, and my car still apologizes to the same traffic "
    "cone every Tuesday."
)
MAX_CHARS = 160


def validate(text: str) -> None:
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow - make.fun entry.

Writes one short Bitcoin price forecast to entry.txt: a specific
Bitcoin price in US dollars for the close of Sunday 6 December 2026
(the day after entries close on 5 December), plus two sentences of
reasoning behind that number.

Stdlib only, deterministic, no network, no clock, no local imports.
The output is the literal text below, written with no trailing newline.
"""
import os

ENTRY = (
    "Bitcoin closes Sunday 6 December at $54,600. "
    "The 11% flush to $52,033 on quantum-security fears exhausted "
    "forced sellers, and the bounce retraces 38% of the "
    "$58,857-to-$52,033 drop. "
    "A daily close below $50,800 proves this wrong."
)


def main():
    # Gate: the sealed scorer requires /output/entry.txt to be UTF-8
    # text of 1-280 characters, not only whitespace. Check before
    # writing so a bad entry fails loudly instead of producing bad output.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be clean text with no newline")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

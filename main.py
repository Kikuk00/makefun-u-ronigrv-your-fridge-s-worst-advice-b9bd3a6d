#!/usr/bin/env python3
"""Your Fridge's Worst Advice — entry program.

Writes one line of terrible advice from a smart home device to its owner
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python 3.13, standard library only. Deterministic: the same line is
written on every run.
"""

import os
from pathlib import Path

# One line from a robot vacuum, honestly trying to help its owner.
LINE = "I hid your keys under the rug, so the only way out of the house is a clean floor."


def main() -> None:
    # Gate self-check: the entry must be 1-280 characters, not only whitespace.
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        raise SystemExit("entry line fails the 1-280 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()

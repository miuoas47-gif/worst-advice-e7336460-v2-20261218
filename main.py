#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single line (1-140 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os
from pathlib import Path

# Revision notes: the first draft jumped from the advice straight to
# co-owning a boat, so the cause was missing, and "only pays in jerky"
# left the cost vague. "One handshake later" closes the causal loop by
# echoing the advice, "sinking boat" replaces the clunky "boat that
# sinks, with a man named Dale", and "pays his half in jerky" makes the
# ongoing cost concrete while keeping "jerky" as the final punch word.
LINE = (
    "Grandpa said 'a handshake is a contract'; one handshake later, "
    "I co-own a sinking boat with Dale, who pays his half in jerky."
)


def main() -> None:
    # Guard the brief at runtime: one line only, 1-140 characters,
    # never only whitespace. Deterministic: same bytes every run.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

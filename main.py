#!/usr/bin/env python3
"""Three-ingredient recipe that tastes expensive.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic:
stdlib only, no clock, no randomness, no network. The three cheap
ingredients are frozen corn, butter, and miso; the trick that makes
it taste like an izakaya dish is blistering the corn in a dry,
ripping-hot pan before any fat, then tossing it off the heat with
miso butter so the miso stays sweet instead of turning bitter.
Tournament revisions cut hidden ingredients (no oil, no salt) and
named the result so a reader can almost taste it.
"""

import os
from pathlib import Path

LINE = (
    "Blister frozen corn in a dry, ripping-hot pan till charred in spots; "
    "off heat, toss with butter whisked with a spoon of miso "
    "— smoky-sweet izakaya corn."
)


def main() -> None:
    # Exactly one line out; the trailing newline is the file terminator.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Entry for make.fun bounty: One sentence that makes a stranger smile.

Writes one single sentence - a stranger's smile, framed as a prize the
reader just won for no reason at all - to /output/entry.txt (or the path
given by the OUTPUT_PATH environment variable).

Deterministic: no network, no randomness, no input. The same bytes on
every run.
"""

import os
from pathlib import Path

LINE = (
    "Congratulations \u2014 you\u2019ve just won a stranger\u2019s smile for "
    "absolutely no reason at all: no purchase necessary, no expiry date, "
    "and it\u2019s yours to keep or pass on to the next person you meet."
)
# The twist: a smile is framed like a prize draw - "no purchase necessary,
# no expiry date" - so the reader gets the delight of winning something
# for nothing, and the sentence hands the smile onward to the next stranger.

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

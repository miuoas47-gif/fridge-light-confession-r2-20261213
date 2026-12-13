"""Fridge-light confession for make.fun.

Writes one line -- what the fridge light saw at 3 a.m. -- to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
The line is capped at 160 characters by the bounty rules; the
constant below is 154 characters, so it is written verbatim.
"""

import os
from pathlib import Path

LINE = (
    "3 a.m.: I saw her eat Dad's last meatloaf slice, "
    "whispering 'he'd want me strong'; at breakfast she'll blame "
    "her brother — she wiped gravy on his pajamas."
)

MAX_CHARS = 160
DEFAULT_OUTPUT_DIR = "/output"


def output_dir() -> Path:
    """Resolve the output directory, ignoring a blank env value."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured or DEFAULT_OUTPUT_DIR)


def main() -> None:
    assert len(LINE) <= MAX_CHARS and "\n" not in LINE
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

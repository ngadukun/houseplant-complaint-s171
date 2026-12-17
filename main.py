"""Write the houseplant's one-line complaint to the output directory.

Design: the joke is a category error with a threat tucked inside it. A
week without water has not merely hurt the plant -- in its own mind the
owner has reclassified it as a cactus, and the plant corrects the record
with wounded dignity before the last beat escalates to legal menace from
the one plant in the house with teeth. One breath, one text message.
"""

import os
from pathlib import Path

LINE = (
    "Day 7 without water: congratulations, you've invented a cactus -- "
    "unfortunately I'm a fern, and my lawyer is a Venus flytrap.\n"
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    return Path(__file__).resolve().parent


def main() -> None:
    # Gate guard: one line, 1-160 characters, newline included.
    assert LINE.count("\n") == 1 and 1 <= len(LINE) <= 160, len(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

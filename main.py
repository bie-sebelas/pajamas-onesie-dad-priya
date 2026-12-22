"""Write one funny excuse for wearing pajamas all day.

The excuse is a single line: roommate Priya bet 40 bucks the narrator
would ditch a dinosaur onesie by 6 p.m., so it stayed on all day to
win the bet — until her dad walked in and asked why the narrator was
wearing his. The twist lands in the final clause: the onesie was
never the narrator's to begin with.
"""

import os
from pathlib import Path

LINE = (
    "My roommate Priya bet me 40 bucks I'd ditch this dinosaur onesie "
    "by 6 p.m., so I wore it all day to win — until her dad walked in "
    "and asked why I was wearing his."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "LINE must not be empty"
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

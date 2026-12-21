#!/usr/bin/env python3
"""His fridge says he has been ready for a second date since spring.

Writes the one-line dating profile to /output/entry.txt.
"""

import shutil
from pathlib import Path

ENTRY = (
    "His fridge here: nine sheet masks, half a rotisserie chicken saved "
    "for someone, and a spare toothbrush still wrapped \u2014 this man has "
    "been ready for a second date since spring."
)


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    for child in output.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the 2030 prediction line to /output/entry.txt.

83 characters (gate limit 160). The joke pairs a believable 2030
household fixture, the robot vacuum in every home, with the one
resident certain to claim it as personal transport: the cat. Warm,
specific, and readable aloud in one breath.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2030, every home will have a robot vacuum "
    "— and every cat will have a chauffeur.\n"
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert line.startswith("In 2030,")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    for child in directory.iterdir():
        if child.is_file():
            child.unlink()
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()

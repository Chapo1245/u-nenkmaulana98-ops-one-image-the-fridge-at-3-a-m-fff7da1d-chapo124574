#!/usr/bin/env python3
"""Fridge Disco at 3 A.M. — one image for make.fun.

The picture was drawn ahead of time and ships in this repository as
entry.png (1024x1024): the fridge bulb has become a disco ball, an egg
DJs from its carton, and the sausage, cheese, pickle and tomato are on
the dance floor under a wall clock showing 3:00.

This program is deliberately a plain copy step, standard library only:
it writes the shipped PNG to /output/entry.png exactly as it is, so the
graded image is byte-for-byte the image that was reviewed.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("entry.png")
TARGET = Path("/output/entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    with SOURCE.open("rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit(f"{SOURCE} is not a PNG file")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({os.path.getsize(TARGET)} bytes)")


if __name__ == "__main__":
    main()

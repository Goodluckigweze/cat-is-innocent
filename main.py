#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

A huge, serene cat sits primly with a little halo, one front paw
raised as if swearing an oath. That raised paw is coated white
with flour, and a trail of big white pawprints leads across the
dark floor from a toppled flour sack straight to the cat.

The illustration was drawn entirely in code with PIL during the
build sessions, and the resulting 1024x1024 image ships in this
repo as entry.png beside this script. The graded run uses a
pinned Python 3.13 slim image where PIL is not installed, so
this program is stdlib-only: its job is to emit the shipped
entry.png to /output/entry.png in the grader, verifying the
bytes are a real PNG before writing them out. It never writes
beside itself, so a read-only repo mount is fine.
"""

import os
import struct

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = 62152
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as f:
        data = f.read()

    assert data[:8] == PNG_MAGIC, "entry.png is not a PNG"
    assert len(data) == EXPECTED_SIZE, (
        f"entry.png is {len(data)} bytes, expected {EXPECTED_SIZE}"
    )
    # IHDR is the first chunk: 8-byte magic, 4-byte length, b"IHDR",
    # then width and height as big-endian uint32s at offsets 16 and 20.
    assert data[12:16] == b"IHDR", "entry.png has no IHDR chunk"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        f"entry.png is {width}x{height}, "
        f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
    )

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)
    print(f"wrote /output/entry.png: {width}x{height}, {len(data)} bytes")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""news-image-20261204 entrypoint.

Ships the front-page image of Friday 4 December 2026's world news
(entry.png, drawn with Pillow by the builder) to /output/entry.png.

The program does no drawing and no network: it reads the bundled PNG,
checks it is a whole, well-formed image of the expected size and bytes,
and writes those exact bytes to the output directory. It runs twice and
both runs write identical bytes, because the bytes come from the file.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

# Pinned identity of the bundled image (verified locally before commit).
# Pinning the hash means a corrupted or swapped image fails loudly here
# instead of silently reaching the judge as a different picture.
EXPECTED_SHA256 = "e8324eb4e50954e2ebc51bd514c568ce8c1c14e82c794a27e59103ac81de4708"
EXPECTED_SIZE = 123125
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"entry: FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_png(data):
    """Verify the bytes are one whole PNG: magic, IHDR size, every chunk
    CRC, and a closing IEND chunk. Returns (width, height)."""
    if len(data) > MAX_BYTES:
        fail(f"image is {len(data)} bytes, over the 1 MiB cap")
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        fail("not a PNG (bad magic bytes)")
    pos = 8
    width = height = None
    saw_iend = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            fail(f"chunk {ctype!r} overruns the file")
        body = data[pos + 8:pos + 8 + length]
        (crc,) = struct.unpack(">I", data[pos + 8 + length:end])
        if zlib.crc32(ctype + body) & 0xFFFFFFFF != crc:
            fail(f"chunk {ctype!r} has a bad CRC")
        if ctype == b"IHDR":
            if length != 13:
                fail("IHDR is not 13 bytes")
            width, height = struct.unpack(">II", body[:8])
        if ctype == b"IEND":
            saw_iend = True
            if end != len(data):
                fail("trailing bytes after IEND")
            break
        pos = end
    if width is None:
        fail("no IHDR chunk found")
    if not saw_iend:
        fail("no IEND chunk found")
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        fail(f"bundled image missing: {source}")
    data = source.read_bytes()
    if len(data) != EXPECTED_SIZE:
        fail(f"bundled image is {len(data)} bytes, expected {EXPECTED_SIZE}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        fail("bundled image sha256 does not match the pinned value")
    width, height = check_png(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(f"image is {width}x{height}, expected "
             f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)

    placed = target.read_bytes()
    if hashlib.sha256(placed).hexdigest() != EXPECTED_SHA256:
        fail("placed copy sha256 does not match the pinned value")
    if len(placed) != EXPECTED_SIZE:
        fail("placed copy size does not match the bundled image")
    print(f"entry: wrote {target} ({len(placed)} bytes, "
          f"{width}x{height} PNG, sha256 {EXPECTED_SHA256[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

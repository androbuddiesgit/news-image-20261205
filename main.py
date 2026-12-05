"""news-image-20261205 entry (Python 3.13, standard library only).

The image is entry.png beside this file: a newspaper front page summing up
Saturday 5 December 2026. The program copies it to /output/entry.png.
The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024
pixels, and the judge sees exactly the bytes copied.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(head: bytes):
    """A PNG's or a JPEG's (width, height) from its first bytes, else None."""
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_sig and head[12:16] == b"IHDR":
        width = int.from_bytes(head[16:20], "big")
        height = int.from_bytes(head[20:24], "big")
        return width, height
    if len(head) < 3 or head[0] != 0xFF or head[1] != 0xD8 or head[2] != 0xFF:
        return None
    # A JPEG: walk its segments to the first frame header (SOF0-SOF15,
    # skipping DHT, JPG and DAC).
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = int.from_bytes(head[at + 5:at + 7], "big")
            width = int.from_bytes(head[at + 7:at + 9], "big")
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + int.from_bytes(head[at + 2:at + 4], "big")
    return None


def picture_refusals(path: str) -> list:
    """Each gate limit the picture at `path` is past, one line each."""
    size_bytes = os.path.getsize(path)
    with open(path, "rb") as fh:
        head = fh.read(4 * 1024 * 1024)
    name = os.path.basename(path)
    dims = picture_size(head)
    found = []
    if size_bytes > MAX_BYTES:
        found.append(
            f"picture cap: {name} is {size_bytes:,} bytes (max {MAX_BYTES:,})"
        )
    if dims is None:
        found.append(
            f"picture: {name} is neither a PNG nor a JPEG whose size can "
            "be read (by its first bytes, whatever its name says)"
        )
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: {name} is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    elif dims[0] < 1 or dims[1] < 1:
        found.append(
            f"picture cap: {name} is {dims[0]}x{dims[1]} pixels (min 1x1)"
        )
    if not found:
        return []
    facts = (
        f"{size_bytes:,} bytes"
        if dims is None
        else f"{size_bytes:,} bytes, {dims[0]}x{dims[1]} pixels"
    )
    return [
        f"main.py: copied {name} ({facts}), but the gate refuses it "
        f"({len(found)} reason{'s' if len(found) != 1 else ''}):",
        *[f"  {line}" for line in found],
    ]


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))
    for line in picture_refusals(source):
        print(line, file=sys.stderr)


if __name__ == "__main__":
    main()

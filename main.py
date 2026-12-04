"""Copy the committed front-page image to the output directory.

Stdlib only. The entry image (entry.png, drawn at build time) lives in this
repository next to this script; this program simply copies it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output), creating the directory if
needed. No network, no randomness: every run writes the same bytes.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

# Self-check the competition gate before copying: the source image must exist,
# be at most 1 MiB, and be at most 1024 by 1024 pixels. Dimensions are read
# from the PNG header with the standard library only (no Pillow on the grader).
if not os.path.isfile(SOURCE):
    raise RuntimeError("entry image fails the gate: entry.png is missing")
size = os.path.getsize(SOURCE)
if size > 1024 * 1024:
    raise RuntimeError(
        f"entry image fails the gate: {size} bytes, must be at most 1 MiB"
    )
with open(SOURCE, "rb") as fh:
    header = fh.read(33)
if header[:8] != b"\x89PNG\r\n\x1a\n":
    raise RuntimeError("entry image fails the gate: entry.png is not a PNG")
width, height = struct.unpack(">II", header[16:24])
if width > 1024 or height > 1024:
    raise RuntimeError(
        f"entry image fails the gate: {width}x{height}, must be at most 1024x1024"
    )

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))

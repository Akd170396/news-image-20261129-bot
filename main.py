#!/usr/bin/env python3
"""Copy the pre-rendered front page to the output directory.

The image (entry.png) is rendered locally by render.py and committed to
this repository. This program only copies it, using the standard library
only, so it runs in the grading sandbox (no Pillow, no fonts, no network)
and writes byte-identical output on every run.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def png_size(path):
    """(width, height) from a PNG's IHDR header, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return (int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big"))


MAX_BYTES = 1048576  # the gate's caps: 1 MiB, 1024 x 1024 pixels
MAX_SIDE = 1024


def gate_warnings(path):
    """One line per gate limit the picture at `path` is past; [] if within."""
    out = []
    nbytes = os.path.getsize(path)
    if nbytes > MAX_BYTES:
        out.append(f"entry.png is {nbytes} bytes (max {MAX_BYTES})")
    size = png_size(path)
    if size is None:
        out.append("entry.png is not a PNG whose size can be read")
    elif size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        out.append(f"entry.png is {size[0]}x{size[1]} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png is missing from the repository")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size != os.path.getsize(src):
        raise SystemExit("copied entry.png differs in size from the source")
    print("wrote", dst, size, "bytes, png size:", png_size(dst))
    for warning in gate_warnings(dst):
        print("gate warning:", warning, file=sys.stderr)


if __name__ == "__main__":
    main()

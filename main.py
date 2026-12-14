#!/usr/bin/env python3
"""Loaf Achieved: copy the final entry image to the output directory.

Stdlib only. Reads entry.jpg next to this file and writes it as
entry.png in MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
import shutil


MAX_BYTES = 1048576  # 1 MiB


def validate(path):
    """Simple validation: JPEG/PNG magic bytes and size <= 1 MiB."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry size {size} out of range (1..{MAX_BYTES})")
    with open(path, "rb") as f:
        head = f.read(8)
    is_jpeg = head[:3] == b"\xff\xd8\xff"
    is_png = head[:8] == b"\x89PNG\r\n\x1a\n"
    if not (is_jpeg or is_png):
        raise ValueError("entry is not a JPEG or PNG image")
    return size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    validate(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()

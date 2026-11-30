#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — entry program.

Writes the tournament champion image to /output/entry.png.

The image is a single AI-generated picture shipped in this repository as
entry.png (900x900 true PNG, 994,199 bytes, under the 1 MiB gate cap).
This program copies it byte-for-byte to /output/entry.png, deterministically:
no network, no randomness, no environment input. A SHA-256 self-check
guards against a corrupted or swapped image file.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

# SHA-256 of the shipped entry.png (tournament champion: kitten with a
# butterfly on its nose, see CANDIDATES.md).
EXPECTED_SHA256 = "e9cc7025591548bc4eccfe9f54b131ab82b31220f54e3482326d39183aa2385e"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing shipped image: {SOURCE}", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as f:
        if f.read(len(PNG_MAGIC)) != PNG_MAGIC:
            print("shipped entry.png is not a PNG file", file=sys.stderr)
            return 1
    if sha256_of(SOURCE) != EXPECTED_SHA256:
        print("shipped entry.png failed its SHA-256 check", file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    if sha256_of(DEST) != EXPECTED_SHA256:
        print("written /output/entry.png failed its SHA-256 check", file=sys.stderr)
        return 1
    print(f"wrote {DEST} ({os.path.getsize(DEST)} bytes, sha256 {EXPECTED_SHA256[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

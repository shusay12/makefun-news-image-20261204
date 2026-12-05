#!/usr/bin/env python3
"""Entry point for news-image-20261204.

Copies the pre-drawn front page (entry.png, produced by
build_image.py in this repository) to the output directory the
grader provides. Standard library only; no network, no randomness,
so every run writes byte-identical output.
"""
import hashlib
import os
import shutil
import sys


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The grader runs this program twice and requires byte-identical
    # output, so verify the copy here rather than trusting it.
    if sha256(src) != sha256(dst):
        print("error: copy mismatch", file=sys.stderr)
        sys.exit(1)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()

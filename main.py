#!/usr/bin/env python3
"""Entry point for the news-image-20261128 entry.

Copies the pre-rendered poster (entry.png, drawn by build_image.py) to
the grader's output directory. Standard library only, no network, and
fully deterministic: the same bytes are written on every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

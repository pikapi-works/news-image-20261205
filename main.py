#!/usr/bin/env python3
"""Entry program for make.fun bounty "Sum up 5 December's world news in one image"
(news-image-20261205). Writes the entry image to /output/entry.png.

Deterministic by construction: it copies the bundled entry.png byte for byte,
so two runs write identical bytes. No network, no clock, no randomness.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")


def main():
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()

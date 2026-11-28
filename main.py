#!/usr/bin/env python3
"""Entry program: copy the repo-carried entry.png to /output/entry.png.
Stdlib only. Deterministic: byte-identical output on every run.
"""
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
DST = Path("/output/entry.png")

DST.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, DST)

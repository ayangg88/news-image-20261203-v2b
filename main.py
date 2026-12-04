#!/usr/bin/env python3
"""news-image-20261203 entry, candidate H: "The Day in Four Acts".

The image sums up the world news of Thursday 3 December 2026 in one
1024x1024 picture: a slim masthead naming the date, then four horizontal
theme bands of three uniform cards each — THE DAY'S LOSSES (Warren
Buffett's death on 1 Dec, Michael Caine's death, the Myanmar bus crash),
WAR & DIPLOMACY (Russian strikes on Kyiv, Kim Jong Un's first state
visit to China, the Gaza clinic strike), PLANET (the strongest El Nino
on record, the Alaska M7.5 and Mexico M6.8 quakes, 41 elephants dead in
Botswana), and MONEY & CULTURE (Nvidia chips smuggled to China, Sinner's
knee surgery, Pantone's 2027 Colour of the Year 'Aqua Splash').
Standard library only, no network, fully deterministic: the same bytes
are written on every run.
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def check_png(path):
    """Verify the file is a whole 1024x1024 PNG within the 1 MiB cap."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png too large: %d bytes" % size)
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if header[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024"
                         % (width, height))
    return size


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size = check_png(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    src_hash = sha256_of(src)
    dst_hash = sha256_of(dst)
    if src_hash != dst_hash:
        raise SystemExit("copy mismatch: %s != %s" % (src_hash, dst_hash))
    print("entry.png: %d bytes, 1024x1024, sha256 %s"
          % (size, dst_hash))


if __name__ == "__main__":
    main()

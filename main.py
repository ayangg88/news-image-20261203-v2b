#!/usr/bin/env python3
"""Publish the v2b news-image entry.

Reads the bundled ``entry.png`` sitting next to this script, checks that it
is exactly the 1024x1024 PNG the judges voted on, and copies it byte for
byte into the output directory. Nothing is re-encoded, so repeated runs
always produce identical bytes and no network access is needed.
"""

import hashlib
import os
import shutil
import struct
import sys

EXPECTED_SHA256 = (
    "ecc2226e41d84e57ac3be37e02061f1a4691a5585062f1e8afaac5a17a7bfd02"
)
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_png_size(blob):
    """Return (width, height) parsed from the IHDR chunk of a PNG blob."""
    if len(blob) < 33 or blob[:8] != PNG_SIGNATURE:
        fail("entry.png is not a PNG file")
    chunk_len = struct.unpack(">I", blob[8:12])[0]
    chunk_type = blob[12:16]
    if chunk_type != b"IHDR" or chunk_len != 13:
        fail("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.png")
    # MAKEFUN_OUTPUT_DIR may name either a directory (the usual case) or
    # the output file itself; accept both so callers do not have to care.
    if os.path.isdir(out_dir):
        destination = os.path.join(out_dir, "entry.png")
    else:
        destination = out_dir

    try:
        with open(source, "rb") as handle:
            blob = handle.read()
    except OSError as exc:
        fail("cannot read entry.png: " + str(exc))

    if len(blob) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(blob))

    width, height = read_png_size(blob)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    digest = hashlib.sha256(blob).hexdigest()
    if digest != EXPECTED_SHA256:
        fail("entry.png SHA-256 mismatch: got " + digest)

    os.makedirs(os.path.dirname(os.path.abspath(destination)), exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(blob)

    # Keep a copy of the verified size next to the output for convenience.
    shutil.copystat(source, destination)
    print("entry.png SHA-256: " + digest)
    print("wrote %s (%d bytes, %dx%d)" % (destination, len(blob), width, height))


if __name__ == "__main__":
    main()

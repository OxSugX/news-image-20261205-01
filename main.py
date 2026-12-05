#!/usr/bin/env python3
"""news-image-20261205 entry: "The World in One Day — Saturday, 5 December 2026".

Copies the pre-rendered entry.png into the Make.fun output folder.

Summarises six world news stories from 5 December 2026:
- the execution of Nidal Hasan at Fort Hood,
- a Houthi missile shot down over Riyadh,
- Fortnite closing Chapter 7,
- Gagan Narang leading the Indian Olympic Association,
- the Falcon 9 NROL-132 launch,
- SpiceJet suspending all scheduled flights for six days.

Stdlib-only, no network, no timestamps, no randomness; the output is
byte-identical on every run.

Example run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Output: $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when the
environment variable is not set).
"""

import hashlib
import os
import sys

CHUNK = 1024 * 1024
EXPECTED_SHA256 = "e7e88115504ff27e0f62adc6be4bfb3049974ff04af4502cdcaf8d581ee9959d"


def output_dir():
    """Return the Make.fun output directory from the environment."""
    for name in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_OUTPUT"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def sha256_hex(path):
    """Return the SHA-256 hex digest of a binary file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            data = handle.read(CHUNK)
            if not data:
                break
            digest.update(data)
    return digest.hexdigest()


def copy_file(source, target):
    """Copy a binary file in chunks; return the number of bytes copied."""
    total = 0
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            data = src.read(CHUNK)
            if not data:
                break
            dst.write(data)
            total += len(data)
    return total


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")
    if not os.path.isfile(source):
        print("error: source file not found: " + source, file=sys.stderr)
        return 1

    out_dir = output_dir()
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created:
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass

    target = os.path.join(out_dir, "entry.png")
    size = copy_file(source, target)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass

    sha = sha256_hex(target)
    if sha != EXPECTED_SHA256:
        print("error: output SHA-256 does not match the pre-rendered image",
              file=sys.stderr)
        return 1

    print("wrote " + target)
    print(str(size))
    print(sha)
    return 0


if __name__ == "__main__":
    sys.exit(main())

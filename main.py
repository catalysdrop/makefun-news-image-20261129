#!/usr/bin/env python3
"""news-image-20261129 entrypoint.

Writes the front page for Sunday 29 November 2026 to the output
directory. The image is built at authoring time and shipped in this
repository as entry.png; this program only copies those exact bytes to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Standard library only. No network, no randomness, no clock: two runs
produce byte-identical output.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: source image missing: {SOURCE}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    if sha256_file(target) != sha256_file(SOURCE):
        print(f"error: copied bytes differ from source: {target}",
              file=sys.stderr)
        return 1
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

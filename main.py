#!/usr/bin/env python3
"""Deliver entry.png (this repository's front-page image) to the output dir.

The picture itself is committed beside this file as entry.png. At run time
we copy it into $MAKEFUN_OUTPUT_DIR (default /output) under the name
entry.png, atomically, then verify the delivered bytes match the source.
"""
import hashlib
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024  # bounty cap: 1 MiB


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png too large: {size} bytes", file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.png")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as out, open(SOURCE, "rb") as src:
            shutil.copyfileobj(src, out)
        os.chmod(tmp, 0o644)
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(dest, 0o644)
    if os.path.getsize(dest) != size or digest(dest) != digest(SOURCE):
        print("delivered file does not match source", file=sys.stderr)
        return 1
    print(f"delivered entry.png ({size} bytes) to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

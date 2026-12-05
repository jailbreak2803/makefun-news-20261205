#!/usr/bin/env python3
"""Deliver this entry's front page as ``entry.png``.

The finished artwork sits next to this script in the repository as
``entry.png``. Running the program copies it, byte for byte, into the
output directory named by the MAKEFUN_OUTPUT_DIR environment variable
(``/output`` when the variable is unset).

The copy lands through a scratch file in the same directory followed
by an atomic ``os.replace``, and the delivered bytes are checked
against the source (size and SHA-256) before the program exits, so a
run either leaves one complete, correct picture or fails loudly.
The delivered file is left readable by everyone (mode 0644): the
collector that picks the outputs up runs as a different user.
"""

import hashlib
import os
import shutil
import sys
import tempfile
from pathlib import Path

NAME = "entry.png"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / NAME
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / NAME

    fd, tmp_name = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as dst, source.open("rb") as src:
            shutil.copyfileobj(src, dst)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    os.chmod(target, 0o644)

    if target.stat().st_size != source.stat().st_size or sha256_of(target) != sha256_of(source):
        target.unlink(missing_ok=True)
        print("error: delivered file does not match source picture", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

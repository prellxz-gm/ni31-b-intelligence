"""Broadsheet publisher for the make.fun news-image harness.

The rendered broadsheet already sits next to this script as entry.png.
All this program does is hand that finished picture over to the folder
the harness asked for, without touching a single pixel. Because the
hand-over is a plain byte-for-byte relay, the picture that comes out is
always identical to the picture that went in: same bytes in, same
bytes out, every run, on every machine.
"""

import os
import sys
from pathlib import Path

PICTURE_NAME = "entry.png"
FALLBACK_OUTBOX = "/output"
OUTBOX_ENV_KEY = "MAKEFUN_OUTPUT_DIR"


def where_this_script_lives() -> Path:
    """Folder holding this file, resolved to an absolute path."""
    return Path(__file__).resolve().parent


def pick_outbox() -> Path:
    """Destination folder: the harness env var wins, else /output."""
    wanted = os.environ.get(OUTBOX_ENV_KEY)
    if wanted:
        return Path(wanted)
    return Path(FALLBACK_OUTBOX)


def relay_picture(source: Path, target: Path) -> int:
    """Copy the picture's bytes and report how many moved."""
    payload = source.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    print(f"Published {len(payload)} bytes from {source.name} to {target}")
    return 0


def run() -> int:
    home = where_this_script_lives()
    source = home / PICTURE_NAME
    if not source.is_file():
        print(f"error: {source} is missing, nothing to publish", file=sys.stderr)
        return 1
    if source.stat().st_size == 0:
        print(f"error: {source} is empty, nothing to publish", file=sys.stderr)
        return 1
    target = pick_outbox() / PICTURE_NAME
    return relay_picture(source, target)


if __name__ == "__main__":
    raise SystemExit(run())

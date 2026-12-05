"""Copy the pre-rendered news broadsheet into the harness output folder.

The entry image itself is rendered ahead of time; this program only
places a byte-identical copy at <output>/entry.png. The operation is
fully deterministic: the same source bytes always yield the same
output bytes, with no randomness and no network access. Re-running it
simply overwrites the target with the same bytes, so repeated runs are
identical and safe to repeat.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    print("Wrote " + target)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Hamster vs. Croissant: The Wordless Rescue.

make.fun entry. The artwork (generated with Muse Image 2) ships beside
this file as entry.png: a tiny hamster in a rope harness dragging a
croissant ten times its size across a wooden counter, a butter-crumb
trail behind it, and a large cat shadow looming in from the side.
Fully wordless -- no speech, captions, or lettering.

Running this file copies entry.png into $MAKEFUN_OUTPUT_DIR
(fallback /output) as entry.png, 1024x1024 PNG.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("entry.png is not a PNG file")
    if os.path.abspath(source) != os.path.abspath(dest):
        shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

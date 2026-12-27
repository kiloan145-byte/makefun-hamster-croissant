"""Rescue, Minus One Bite -- Hamster vs. Croissant: The Wordless Rescue.

make.fun entry. The artwork (generated with Muse Image 2) ships beside
this file as entry.png: a soft storybook scene in which a tiny hamster
drags a croissant many times its size by a red ribbon tied around it.
The rescue is heroic -- minus one bite. The middle of the croissant is
hollowed into a tunnel where a bite was taken clean through it, and the
evidence is all over the rescuer: cheeks ballooned absurdly full and
dusted with crumbs. He is still hauling his prize home; he just could
not wait until he got there. Fully wordless -- no speech, captions, or
lettering anywhere in the frame.

Running this file validates entry.png (PNG signature, 1024x1024 IHDR
dimensions, under 1 MiB) and copies it into $MAKEFUN_OUTPUT_DIR
(fallback /output) as entry.png.
"""

# Rescue note: the croissant arrives home minus one bite -- the tunnel
# through its middle and the hamster's crumb-dusted, ballooned cheeks
# are the whole wordless confession.
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024


def validate_png(path: str) -> int:
    """Check that path is a 1024x1024 PNG under 1 MiB; return its size."""
    size = os.path.getsize(path)
    if size >= MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, not under 1 MiB")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
        )
    return size


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    validate_png(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if os.path.abspath(source) != os.path.abspath(dest):
        shutil.copyfile(source, dest)
    written = validate_png(dest)
    print(f"wrote {dest} ({written} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

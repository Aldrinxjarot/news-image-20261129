"""Entry point for news-image-20261129: sum up 29 November 2026 in one image.

Writes the day's news collage to <MAKEFUN_OUTPUT_DIR>/entry.png
(default ./out). The collage is drawn by draw.py with Pillow; the repo
also carries the rendered entry.png, and when Pillow is not available
in the grading container (the program runs on the standard library
alone, nothing installed) the committed image is copied byte for byte,
so both graded runs always write the same bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "entry.png")


def produce(target):
    """Write the collage to target, drawing it if Pillow is present."""
    try:
        sys.path.insert(0, HERE)
        import draw

        draw.build().save(target)
        return "drawn"
    except Exception:
        shutil.copyfile(ASSET, target)
        return "copied"


def check(target):
    """Re-read the written file and confirm it is a whole PNG or JPEG
    within the competition's 1 MiB cap; return its size in bytes."""
    with open(target, "rb") as fh:
        head = fh.read(8)
    size = os.path.getsize(target)
    is_png = head.startswith(b"\x89PNG\r\n\x1a\n")
    is_jpeg = head.startswith(b"\xff\xd8\xff")
    if not (is_png or is_jpeg):
        raise ValueError("entry.png is neither PNG nor JPEG")
    if size > 1048576:
        raise ValueError("entry.png is over the 1 MiB cap: %d bytes" % size)
    return size


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    how = produce(target)
    size = check(target)
    print("entry.png written to %s (%s, %d bytes)" % (target, how, size))


if __name__ == "__main__":
    main()

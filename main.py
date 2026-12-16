"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Entry program for the make.fun picture bounty
u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10.

The picture itself (entry.png, 1024x1024) ships in this repository next
to this file. This program only copies it to the output directory the
grader provides, so the run is fully deterministic and needs no
third-party library at all (standard library only).
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")

    shutil.copyfile(source, destination)
    print("wrote %s (%d bytes)" % (destination, os.path.getsize(destination)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

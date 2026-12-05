"""Write the finished front page to /output/entry.png.

The image is rendered at build time by render.py and shipped in assets/.
This program only copies it to the output path the grader hands it,
so it runs with no network and no dependencies beyond the standard library.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "assets", "entry.png")
    if len(sys.argv) > 1:
        dest = sys.argv[1]
    else:
        dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        dest = os.path.join(dest, "entry.png")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(src, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")


if __name__ == "__main__":
    main()

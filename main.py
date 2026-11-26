"""news-image-20261125 entry runner (stdlib only).

Copies the pre-rendered front page (entry.png, built at build time by
gen.py) into the grader-provided output directory. No third-party
imports: the grader image is stdlib-only, so this file must run with
nothing but the standard library.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size <= 0 or size > 1024 * 1024:
        print("entry.png size out of range: %d bytes" % size, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())

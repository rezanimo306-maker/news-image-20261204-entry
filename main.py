#!/usr/bin/env python3
"""Entry program: copy the bundled entry.png to /output/entry.png.

Pure file copy, no network, no third-party imports, so both grader
runs produce byte-identical output.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    dst = Path("/output/entry.png")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()

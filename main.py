#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261125.

Writes the shipped front-page image for Wednesday 25 November 2026 to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png): a one-page
summary of the day's world news across six stories: Hormuz shipping,
strikes in Saudi Arabia and Ukraine, Sudan drones, the COP31 talks,
and a Huawei verdict.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

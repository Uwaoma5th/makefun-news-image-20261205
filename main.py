#!/usr/bin/env python3
"""Sum up 5 December 2026's world news in one image.

Entry for make.fun bounty news-image-20261205.

The program writes one image to /output/entry.png: a newspaper front page
("THE WORLD IN ONE DAY") summing up Saturday 5 December 2026 — the US
military execution of Fort Hood gunman Nidal Hasan by firing squad,
Russian strikes killing at least 12 in Ukraine, eight hostages killed at
the Reko Diq mine in Pakistan, a tunnel truck fire killing 26 in Fujian,
an F-16 going down near the Strait of Hormuz, Trump naming Mike Waltz
press secretary, and Gambians voting as Barrow seeks a third term.

The image (news.png, rendered at build time with Pillow) is bundled in this
repository, and this program copies it to /output/entry.png. Pure standard
library, no network, fully deterministic: every run writes the same bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

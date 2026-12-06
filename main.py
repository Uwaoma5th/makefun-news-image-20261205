"""Publish the bundled newspaper front page as the competition entry.

The front page image is rendered at build time and shipped next to this
script as news.png. This program's only job is to place an exact copy of
that image where the harness reads the entry from, /output/entry.png.
It does no rendering, fetches nothing from the network, and writes the
same bytes on every run.
"""

from pathlib import Path
import shutil
import sys


BUNDLED_PAGE = Path(__file__).resolve().parent / "news.png"
ENTRY_PATH = Path("/output/entry.png")


def publish_front_page() -> Path:
    """Copy the bundled front page to the entry location.

    Returns the path that was written. Fails loudly when the bundled
    image is absent instead of silently producing no entry.
    """
    if not BUNDLED_PAGE.is_file():
        raise FileNotFoundError(
            f"bundled front page not found: {BUNDLED_PAGE}"
        )
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(BUNDLED_PAGE, ENTRY_PATH)
    return ENTRY_PATH


def main() -> int:
    try:
        written = publish_front_page()
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"entry written to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

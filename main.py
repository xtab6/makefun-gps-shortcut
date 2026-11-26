"""The GPS Swears It Was a Shortcut — entry program.

Writes the GPS's one-line excuse for sending the driver down the wrong
road to /output/entry.txt: the map routed the driver through a film set,
so the wrong turn was really a supporting role in a car chase.

Deterministic: no network, no randomness, no clock, no input. The excuse
is a fixed 124-character line, inside the competition's 200-character cap,
written as UTF-8 with no trailing newline. Only the contents of the
output folder are cleaned; the folder itself is never removed.
"""

import os
import shutil

LINE = (
    "The map sent us through a film set, so technically you did not "
    "take a wrong turn, you took a supporting role in a car chase."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 200


def clean_output_dir(path):
    """Remove the output folder's contents, leaving the folder in place.

    Handles nested directories and symlinks: directories (that are not
    symlinks) are removed recursively, everything else is unlinked.
    """
    for name in os.listdir(path):
        item = os.path.join(path, name)
        if os.path.isdir(item) and not os.path.islink(item):
            shutil.rmtree(item)
        else:
            os.remove(item)


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("entry line is %d chars, cap is %d" % (len(LINE), MAX_CHARS))
    if LINE.strip() == "":
        raise SystemExit("entry line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clean_output_dir(OUTPUT_DIR)

    target = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt mismatch: wrote %r" % written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

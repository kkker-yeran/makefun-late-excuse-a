#!/usr/bin/env python3
"""Output the funniest one-line excuse for being late to /output/entry.txt.

The entry is a single fixed line. Before writing, the program validates
the text (non-empty, single line, within a sane length) and refuses to
produce a partial or corrupted file: on any failure it exits non-zero
and leaves any previously written entry untouched.
"""

import os
import sys

ENTRY = "My alarm and I had a disagreement. It rang, I negotiated, and somehow we both lost \u2014 mostly me, obviously."

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 280


def validate_entry(text):
    """Check the entry is a single non-empty line of acceptable length."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
        )
    return text


def write_entry(path, text):
    """Write the validated entry, then set explicit 0644 permissions so
    the grader can read it."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)


def main():
    try:
        entry = validate_entry(ENTRY)
        write_entry(OUTPUT_PATH, entry)
    except (ValueError, OSError) as exc:
        print("error: failed to produce entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(entry), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""One-line entry for the make.fun mosquito bounty.

Slug: u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46

The brief asks for one funny line of at most 100 characters, spoken
by the mosquito that found its target at 3 a.m., naming the time,
the place in the room and where on the body it bit. No explanation,
no second line. This program writes that single line to entry.txt
in the output directory.
"""

import os

# The winning line, pinned exactly as measured: 85 characters.
# Time 3:07 a.m., room place the lampshade, bite spot the ankle
# exactly where the sock quit halfway. Any rewording needs a fresh
# pairwise tournament first, so this string stays untouched.
LINE = (
    "3:07 a.m., lampshade to ankle: I bit where your sock quit "
    "halfway and took its shift."
)
EXPECTED_LENGTH = 85


def output_dir():
    """MAKEFUN_OUTPUT_DIR when set, otherwise /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    """Self-check the gate: UTF-8, 1-100 chars, one line, no controls.

    Control characters are detected by code point only; this source
    file deliberately contains no escape sequences at all.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    encoded = line.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if decoded != line:
        raise ValueError("entry must round-trip as UTF-8")
    if not 1 <= len(line) <= 100:
        raise ValueError("entry must be 1-100 characters")
    if chr(10) in line or chr(13) in line:
        raise ValueError("entry must be exactly one line")
    for ch in line:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if line.strip() != line:
        raise ValueError("entry must not have leading or trailing space")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def write_entry(line, out):
    """Validate the pinned line, then write it with one trailing newline."""
    validate(line)
    if len(line) != EXPECTED_LENGTH:
        raise ValueError("pinned line length changed; re-measure before writing")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + chr(10))
    return path


def main():
    path = write_entry(LINE, output_dir())
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()

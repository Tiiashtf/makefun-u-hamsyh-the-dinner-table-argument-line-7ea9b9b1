#!/usr/bin/env python3
"""Dinner-table argument line: one sentence, written to entry.txt.

This program carries a single original sentence that argues an
unpopular food opinion, and writes it out exactly the same way on
every run. There is no randomness, no network access and nothing to
read in: the sentence lives in the source, and the file it writes
is always the same bytes.
"""

import os
import shutil
import sys

OPINION = (
    "The correct way to eat a burger is upside down, and everyone holding "
    "it the right way up is just eating the mess they deserve."
)

# The sealed gate for this bounty: entry.txt must hold UTF-8 text of
# 1 to 180 characters, and more than whitespace.
LIMIT = 180


def empty_directory(directory):
    """Clear a directory's contents without removing the directory.

    A grader can hand this program an output folder owned by root
    inside a sticky parent directory, where removing the folder
    itself would fail. So only what sits inside it goes away: plain
    files and links are unlinked, subdirectories are removed whole,
    and anything else (a fifo, a socket) is unlinked too. Links are
    never followed.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or not os.path.isdir(path):
            os.unlink(path)
        else:
            shutil.rmtree(path)


def write_and_check():
    """Write the sentence to entry.txt, then read it back and check it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        # A stray file sitting where the folder should be would make
        # makedirs fail, so move it out of the way first.
        os.unlink(out_dir)
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    empty_directory(out_dir)

    payload = OPINION.encode("utf-8")
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "wb") as handle:
        handle.write(payload)

    with open(entry_path, "rb") as handle:
        stored = handle.read()
    if stored != payload:
        print("entry.txt is not the sentence this program meant to write",
              file=sys.stderr)
        return 1
    text = stored.decode("utf-8")
    if text != OPINION:
        print("entry.txt does not decode back to the sentence", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= LIMIT or not text.strip():
        print("entry.txt is outside the 1-180 character gate", file=sys.stderr)
        return 1
    return 0


def main():
    return write_and_check()


if __name__ == "__main__":
    raise SystemExit(main())

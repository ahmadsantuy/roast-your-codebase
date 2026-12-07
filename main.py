#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — entry program.

Writes a single-sentence roast to the make.fun output file. The sentence
names one concrete flaw — a login validator that waves everything through —
and lands the joke on a list of three absurd approvals.
"""

import os

LINE = "A function called validateUser has approved 10,000 logins, including an empty string, a picture of a cat, and the word 'admin'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = LINE + "\n"
    # Gate: entry.txt must hold 1 to 180 characters of UTF-8 text.
    # Measure bytes, not characters: a multi-byte character counts once
    # in len() but takes several bytes on disk.
    size = len(text.encode("utf-8"))
    assert 1 <= size <= 181, "entry out of gate range"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

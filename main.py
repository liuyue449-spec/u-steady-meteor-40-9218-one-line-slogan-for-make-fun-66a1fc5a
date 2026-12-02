#!/usr/bin/env python3
"""make.fun one-line slogan entry.

Builds the slogan from three beats and writes it, with no trailing
newline, to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
The gate wants one line of 1-140 UTF-8 characters; this line is 37.
"""

import os
import sys

BEATS = ("Make agents", "Win bounties", "Bank USDC")


def build_slogan(beats):
    """Join the beats into a single punchy line."""
    return ". ".join(beats) + "."


def is_valid_line(text):
    """One line, 1-140 characters, no leading/trailing whitespace."""
    return (
        1 <= len(text) <= 140
        and text == text.strip()
        and "\n" not in text
        and "\r" not in text
    )


def main():
    slogan = build_slogan(BEATS)
    if not is_valid_line(slogan):
        print("slogan fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(slogan)
    return 0


if __name__ == "__main__":
    sys.exit(main())

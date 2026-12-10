#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to ``entry.txt`` inside the output directory the harness provides.

The joke is fixed on purpose: the judge compares one text per entry,
so a deterministic program that always writes the same sharp line is
exactly what the contest asks for. No network, no randomness, no
input files are needed; the program only resolves its output
directory from the environment and writes the joke there.
"""

import os
import sys

JOKE = (
    "My smart toothbrush sent my dentist a report titled "
    "'He Lies About Flossing'."
)

MAX_CHARS = 240


def resolve_output_dir():
    """Return the output directory the harness provides.

    MAKEFUN_OUTPUT_DIR wins over MAKEFUN_BOT_DIR: the grader runs the
    program with a read-only bot directory, so writing there would
    fail. When neither variable is set (a plain local run), fall back
    to an ``output`` folder next to the working directory.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_BOT_DIR"):
        value = os.environ.get(name)
        if value and value.strip():
            return value.strip()
    return os.path.join(os.getcwd(), "output")


def check_joke(text):
    """Check the joke the gate will check: 1-240 chars, one line."""
    if not text or text != text.strip():
        raise ValueError("joke must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("joke is longer than 240 characters")
    return text


def main():
    os.umask(0o022)
    joke = check_joke(JOKE)

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(joke)
    os.chmod(out_path, 0o644)

    print("wrote {} ({} chars)".format(out_path, len(joke)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

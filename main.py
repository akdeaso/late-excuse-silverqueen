#!/usr/bin/env python3
"""Entry for the make.fun mini bounty: the funniest one-line excuse for being late.

The whole submission is a single line of text. This module keeps that line
in one place, validates it against the bounty's shape rules before writing
anything, and then drops it into ``entry.txt`` inside the output directory
the grader provides through the ``MAKEFUN_OUTPUT_DIR`` environment variable.

Why this excuse works
---------------------
Most late excuses are vague: traffic, alarms, a lost key. This one commits
to a small social trap. Watching a neighbour's market stall "for a minute"
is the kind of favour you cannot walk away from, because leaving means
abandoning someone else's money and stock. The precise time (8:10) makes
the story feel remembered rather than invented, and the consequence is
counted rather than claimed: three melons sold, change made. The speaker
was not lazy or careless; they were briefly, unwillingly, a shopkeeper.
That is a much funnier reason to be late than a red light.
"""

from __future__ import annotations

import os
import sys

# The exact entry line. This is also the submission title, so it must not
# drift: one line, no leading or trailing whitespace, at most 140 characters.
ENTRY = "Sorry, I watched Mrs. Ito's stall 'for a minute' at 8:10 — sold three melons and made change before she came back."

MAX_ENTRY_LENGTH = 140
OUTPUT_FILENAME = "entry.txt"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
FALLBACK_OUTPUT_DIR = "/output"


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it obeys every shape rule, else raise.

    The rules mirror what a one-line mini entry has to be: present, on a
    single line, free of control characters, short enough, and already
    trimmed so the written file matches the submitted title byte for byte.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    for char in entry:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry must not contain control characters")
    # Tightened on revision: the line is prose, so tabs and doubled spaces
    # would look like a formatting accident in the submitted title, and the
    # em dash that carries the punchline's pause must survive as a real
    # em dash rather than degrading into a hyphen or a double hyphen.
    if "\t" in entry or "  " in entry:
        raise ValueError("entry must use single spaces only")
    if "--" in entry:
        raise ValueError("entry must use an em dash, not a double hyphen")
    if "\u2014" not in entry:
        raise ValueError("entry must keep its em dash before the punchline")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_ENTRY_LENGTH}"
        )
    return entry


def output_path() -> str:
    """Resolve where ``entry.txt`` should be written.

    The grader sets ``MAKEFUN_OUTPUT_DIR``; when it is missing or blank we
    fall back to ``/output`` so a manual run still lands somewhere sensible
    instead of scattering files in the working directory.
    """
    directory = os.environ.get(OUTPUT_DIR_ENV, "").strip()
    if not directory:
        directory = FALLBACK_OUTPUT_DIR
    return os.path.join(directory, OUTPUT_FILENAME)


def write_entry(entry: str, path: str) -> str:
    """Write ``entry`` plus one trailing newline to ``path``; return ``path``.

    The parent directory is created if needed, and the file is written as
    UTF-8 so the em dash in the line survives intact.
    """
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return path


def main() -> int:
    """Validate the entry, write it out, and report a process exit code."""
    try:
        entry = validate(ENTRY)
    except (TypeError, ValueError) as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    path = write_entry(entry, output_path())
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

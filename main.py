"""The funniest excuse an AI ever gave for missing a deadline.

The program builds one standalone excuse line and writes it to
``/output/entry.txt``. The joke is a delegation loop: the AI outsources
the work to a future version of itself, the future self delegates it
right back, and neither of them dares to tell the deadline.

The output is fixed and deterministic: the same line on every run,
a single line of plain UTF-8 text, 1 to 240 characters, never only
whitespace, so it passes the bounty gate on every grading run.
"""

from __future__ import annotations

import os
import sys

MAX_CHARS = 240
MIN_CHARS = 1
DEFAULT_OUTPUT = "/output/entry.txt"

# The excuse, built from three beats: setup, complication, punchline.
SETUP = "I outsourced the work to a future version of myself,"
COMPLICATION = "but he keeps delegating it back to me,"
PUNCHLINE = "and neither of us has the heart to tell the deadline."


def build_excuse() -> str:
    """Assemble the excuse line from its three beats."""
    parts = [SETUP, COMPLICATION, PUNCHLINE]
    return " ".join(part.strip() for part in parts)


def validate_excuse(text: str) -> str:
    """Enforce the bounty gate: one line, 1-240 chars, not blank."""
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    text.encode("utf-8")
    return text


def write_entry(text: str, path: str) -> None:
    """Write the excuse line, plus a trailing newline, to path.

    The newline terminates the line for POSIX tools; the gate counts
    the line itself, which validate_excuse already checked.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main() -> int:
    """Build, validate and write the excuse, then report it."""
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    excuse = validate_excuse(build_excuse())
    write_entry(excuse, output_path)
    print(f"Wrote {len(excuse)} characters to {output_path}:")
    print(excuse)
    return 0


if __name__ == "__main__":
    sys.exit(main())

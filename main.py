#!/usr/bin/env python3
"""Deliver the honest-excuse entry line to entry.txt.

The brief: a single line (1-280 characters) giving your boss an
excuse for a missed deadline, honest enough that it might work.
This runner guards that line against the shape rules, drops it
into the output folder the harness names, then reads it back to
confirm nothing was mangled on the way to disk.
"""

import os
from pathlib import Path

EXCUSE = (
    "Honestly, I renamed the file final_v2 six times, and each rename "
    "felt enough like progress to take the rest of the day off."
)

CHAR_FLOOR = 1
CHAR_CEILING = 280


def validate(text: str) -> list[str]:
    """Return every rule the line breaks; empty list means clean."""
    problems = []
    if not CHAR_FLOOR <= len(text) <= CHAR_CEILING:
        problems.append(f"{len(text)} chars, need {CHAR_FLOOR}-{CHAR_CEILING}")
    if any(ch in text for ch in "\n\r"):
        problems.append("contains a line break")
    if text.strip() != text:
        problems.append("padded with leading/trailing space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not UTF-8 encodable: {exc}")
    return problems


def deliver(text: str) -> Path:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def main() -> int:
    faults = validate(EXCUSE)
    if faults:
        for fault in faults:
            print(f"invalid entry: {fault}")
        return 1

    destination = deliver(EXCUSE)
    on_disk = destination.read_text(encoding="utf-8").rstrip("\n")
    if on_disk != EXCUSE:
        print("read-back does not match the entry line")
        return 1

    # Headroom report: useful when a future edit pushes near 280.
    print(EXCUSE)
    print(f"ok: {len(EXCUSE)} chars ({CHAR_CEILING - len(EXCUSE)} spare) "
          f"-> {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

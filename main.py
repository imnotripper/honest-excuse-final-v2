"""Honest excuse entry: one line, delivered to entry.txt.

The whole entry is a single excuse for missing a deadline, honest
enough it might actually work. This program checks the line against
the competition's shape rules (UTF-8 text, 1-280 characters, one
line) and writes it, unchanged, into the output directory as
entry.txt.

Run it by hand:
    mkdir -p out
    MAKEFUN_OUTPUT_DIR=out python3 main.py
    cat out/entry.txt
"""

import os
import sys
from pathlib import Path

# The winning excuse: renaming final_v2 as fake progress — a
# confession every boss recognises, twist in the final clause.
LINE = (
    "Honestly, I renamed the file final_v2 six times, and each "
    "rename felt enough like progress to take the rest of the day off."
)

MIN_CHARS = 1
MAX_CHARS = 280


def check_line(text: str) -> None:
    """Fail loudly if the line breaks the one-line rules."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"line must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line, no newlines")
    if text.strip() != text:
        raise ValueError("line must not carry leading/trailing space")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    # The scorer reads UTF-8; prove the line encodes cleanly and
    # stays one physical line on disk (no embedded line breaks).
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("line must round-trip as UTF-8")


def output_dir() -> Path:
    """Where the grader expects entry.txt (MAKEFUN_OUTPUT_DIR)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    check_line(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    if target.read_text(encoding="utf-8") != LINE:
        raise RuntimeError(f"{target} does not match the entry line")
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

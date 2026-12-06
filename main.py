#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase entry.

Writes one brutally honest, funny line naming a specific flaw of a messy
codebase to /output/entry.txt.

The line is kept as a plain constant and validated before it is written,
so a bad edit can never produce an empty, multi-line, or over-long entry.
"""

import os

# The entry: one line, 154 characters, naming a specific, real flaw.
LINE = (
    "Our utils folder has a function called temp_fix_final_v2 that nobody "
    "remembers writing, and deleting it takes down auth, billing, and the "
    "CEO's dashboard."
)

MAX_ENTRY_CHARS = 180  # bounty limit: 1-180 characters


def validate_line(line: str) -> str:
    """Check the entry line meets the bounty rules and return it unchanged.

    Rules: non-empty, non-whitespace only, a single line, 1-180 chars.
    Raises ValueError with a specific reason when a rule is broken.
    """
    if not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, must be 1-{MAX_ENTRY_CHARS}"
        )
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the validated entry line to entry.txt; return the file path."""
    checked = validate_line(line)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(checked + "\n")
    return path


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()

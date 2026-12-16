#!/usr/bin/env python3
"""Emit a single one-liner joke to entry.txt.

The bounty gate is plain: /output/entry.txt must be UTF-8 text of
1 to 200 characters and not only white space. This script keeps the
line in one constant, writes it verbatim (plus a trailing newline),
and can self-check the gate with --verify. No network, no randomness,
standard library only, so every run produces identical bytes.
"""

import os
import sys

# The entry itself: one sentence, an autocorrect mishap that turns
# into an accidentally honest excuse for running late.
LINE = (
    "Autocorrect changed 'I'm on my way' to 'I'm on my wifi,' "
    "which was accidentally the most honest excuse I've ever sent."
)


def output_path() -> str:
    """Where entry.txt belongs, honouring the harness overrides.

    ENTRY_OUT, when set, names the exact output file; otherwise the
    file lands in MAKEFUN_OUTPUT_DIR (default /output) as entry.txt.
    """
    override = os.environ.get("ENTRY_OUT")
    if override:
        return override
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def write_entry() -> str:
    """Create the output directory if needed and write the line."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return path


def verify() -> None:
    """Assert the gate conditions and report the character count."""
    assert 1 <= len(LINE) <= 200, f"length {len(LINE)} outside 1..200"
    assert LINE.strip(), "line is only white space"
    # Single sentence: exactly one terminal full stop, at the end.
    assert LINE.endswith(".") and LINE.count(".") == 1, "not one sentence"
    assert "\n" not in LINE, "line must stay on one line"
    print(LINE)
    print(f"{len(LINE)} characters")


def main(argv: list[str]) -> int:
    if "--verify" in argv:
        verify()
        return 0
    path = write_entry()
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

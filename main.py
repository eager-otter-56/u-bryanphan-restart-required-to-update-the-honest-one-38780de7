#!/usr/bin/env python3
"""Writes the one-line entry for Restart Required to Update."""
import os

ENTRY = (
    "Restart required now: you clicked 'Remind me tomorrow' 47 times, "
    "so tomorrow is during your boss's screen-share, and your unsaved "
    "spreadsheet gets to watch the blue wheel spin."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

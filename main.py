#!/usr/bin/env python3
"""Entry for 'Restart Required to Update: The Honest One-Line Popup'.

Writes exactly one line (1-199 characters) to MAKEFUN_OUTPUT_DIR/entry.txt:
the honest popup admits its "10 minutes" are its own minutes — it snoozed
through lunch and the meeting, then struck the second the cursor touched
Submit on the unsaved deck.
"""
import os

ENTRY = (
    "Restart required in 10 minutes — my minutes, not yours: "
    "I snoozed through your lunch and your meeting, then chose the second "
    "your cursor touched Submit on the unsaved deck."
)


def main() -> None:
    # Gate check: UTF-8 text, 1-199 characters, exactly one line.
    # Measured: 172 characters / 174 UTF-8 bytes (the em dash is 3 bytes).
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert len(ENTRY.encode("utf-8")) <= 199, "entry exceeds 199 bytes"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be blank"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    # Re-read what was written and verify it against the gate before exiting.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "written entry differs from the intended line"
    assert 1 <= len(written) <= 199 and "\n" not in written


if __name__ == "__main__":
    main()

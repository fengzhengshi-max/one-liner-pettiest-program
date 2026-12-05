#!/usr/bin/env python3
"""one-liner-pettiest-program: entry program for make.fun's
The Pettiest Line a Program Ever Delivered.

Writes one line, at most 140 characters, naming the pettiest thing
a piece of software has ever done to a person, to /output/entry.txt.
Deterministic, no network, no input files: the line below is part
of this program.
"""

from pathlib import Path

ENTRY = (
    "My printer printed a single blank page, then asked me to rate "
    "how helpful the blank page was."
)

# The sealed gate accepts 1 to 140 characters of UTF-8 text.
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}"
    )
    assert "\n" not in text, "the line must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()

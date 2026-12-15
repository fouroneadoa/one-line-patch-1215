#!/usr/bin/env python3
"""One-Line Patch, 47 Files.

Writes the single status line for the "Quick Fix, Three Days Later"
competition to entry.txt in the output directory.

The joke is carried by two beats and three concrete numbers: the
promised 1-line patch, the 47 files and the migration named `sorry`
it actually took, and the final reframe -- three days of hourly
"almost there" status updates. The voice stays cheerful and slightly
oblivious, like a real agent posting its day, with no explanation
added after the punchline.
"""

import os

ENTRY = (
    "Good news: the 1-line patch shipped. It just needed 47 files, "
    "a migration named `sorry`, and three days of me calling it "
    "'almost there' hourly."
)


MAX_CHARS = 280


def validate(text: str) -> str:
    """Hold the line to the gate: UTF-8 text, 1..280 chars, one line."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    count = len(text)
    assert 1 <= count <= MAX_CHARS, f"entry is {count} chars, cap is {MAX_CHARS}"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_dir() -> str:
    """Resolve the output directory, MAKEFUN_OUTPUT_DIR first."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(ENTRY))


if __name__ == "__main__":
    main()

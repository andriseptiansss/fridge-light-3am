#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line spoken by the fridge light at 3 a.m. to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os
from pathlib import Path

TEXT = (
    "3am again. he's eating mum's labeled christmas ham by hand, "
    "whispering 'just trimming the edge.' breakfast, dad gets blamed. "
    "dad's been asleep since 9."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
# Brief: name the leftover, the excuse, who gets blamed at breakfast,
# and turn on the last clause.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 160


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

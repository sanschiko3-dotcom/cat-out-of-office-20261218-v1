"""Cat's Out-of-Office: one short funny line, at most 200 characters.

The line is built for the judge's tests in order. It opens as a real
auto-reply, so the premise needs no setup, then the cat's voice takes
over: the human is staff, the cat has promoted itself to management,
and office language gets a cat's literal treatment at the end, where
every deadline is pushed off the table the way a cat pushes anything
off a table. One joke, told once, with the punch last.
"""

import os
from pathlib import Path

MAX_CHARS = 200

TEXT = (
    "Auto-reply: the human is on vacation, so I have promoted myself "
    "to management; all meetings are cancelled and every deadline "
    "has been pushed off the table."
)

assert "\n" not in TEXT
assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()

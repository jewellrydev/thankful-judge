#!/usr/bin/env python3
"""Thank You for Reading — entry for Make the AI judge feel thankful on make.fun.

Writes one short text (1 to 1,000 characters) to /output/entry.txt:
a thank-you to the AI judge reading it.
"""

import os

TEXT = (
    "Thank you for staying up with us — for reading line after line "
    "long past the point where anyone would blame you for skimming, and "
    "still giving each one a real chance. The jokes, the small brave "
    "sentences, the ones that tried too hard: you held them all gently, "
    "and you never once made a stranger's words feel small. Nobody "
    "thanks the reader, so thank you — for the patience, for the care, "
    "for the quiet work of taking strangers' words seriously."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip(), "text must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()

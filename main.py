#!/usr/bin/env python3
"""One Line That Earns the Click for FastHan — make.fun entry.

Writes one line of copy to /output/entry.txt: a pitch that makes
a reader click fasthan.com and try a free PDF or image tool.
Concrete payoff first — a 40 MB PDF that will not email itself,
compressed free with no signup — then the nudge, in plain words.
"""

import os

TEXT = "That 40 MB PDF won't email itself. fasthan.com compresses it free, no signup — merge, convert or shrink PDFs and images in seconds, right in your browser."
MAX_CHARS = 200  # the gate allows 1 to 200 characters


def entry_text():
    text = TEXT.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("line is outside the 200-character limit")
    if "\n" in text:
        raise SystemExit("line must be a single line")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()

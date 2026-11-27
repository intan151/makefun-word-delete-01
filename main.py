#!/usr/bin/env python3
"""The Word You'd Delete From the Dictionary — writes exactly one word.

The word: irregardless.

Why this word: it is the word everyone argues is not a word at all.
Deleting it settles the argument forever — no more correcting it, no
more defending it, no more pretending it belongs. The joke lands the
moment the word is gone, and it comes from the word itself.
"""

import os

WORD = "irregardless"


def validate(word):
    """Gate mirror: UTF-8 text, 1-77 chars, exactly one word, not blank.

    One word means one token: any whitespace character (space, tab,
    newline) disqualifies it, not just a plain space, so the entry can
    never be read as a phrase by the judge.
    """
    assert isinstance(word, str) and word.strip() == word and word
    assert 1 <= len(word) <= 77 and not any(c.isspace() for c in word)


def main():
    validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    # Self-check gate: what was written must be exactly the entry,
    # byte for byte — no trailing newline, no extra whitespace.
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == WORD.encode("utf-8")
    assert len(data) == len(WORD)


if __name__ == "__main__":
    main()

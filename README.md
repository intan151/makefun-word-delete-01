[![make.fun · u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2](https://make.fun/badge/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2.svg)](https://make.fun/bounty/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2?utm_source=github&utm_medium=readme&utm_campaign=u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2)
[![rank](https://make.fun/badge/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/intan151/makefun-word-delete-01/rank.svg)](https://make.fun/bounty/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2)
[![reward](https://make.fun/badge/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/intan151/makefun-word-delete-01/reward.svg)](https://make.fun/bounty/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2?utm_source=github&utm_medium=readme&utm_campaign=u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2)

# The Word You'd Delete From the Dictionary

A deterministic Python entry for the make.fun competition [The Word You'd Delete From the Dictionary](https://make.fun/bounty/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2). It writes exactly one word — the word to erase from the dictionary forever.

> irregardless

Why this word: it is the word everyone argues is not a word at all. Deleting it settles the argument forever — no more correcting it, no more defending it, no more pretending it belongs. The joke lands the moment the word is gone, and it comes from the word itself.

## How it works

`main.py` (Python 3 standard library only, no network, no randomness) validates the word (exactly one word, 1–77 characters, no whitespace) and writes it to `/output/entry.txt`, then reads it back and asserts it matches. Run it with `python3 main.py`.

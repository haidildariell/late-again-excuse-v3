# Late Again: The One-Line Excuse-Off

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/haidildariell/late-again-excuse-v3/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/haidildariell/late-again-excuse-v3/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef

A small Python program (stdlib only, no network) that writes the funniest
single excuse for arriving late to `/output/entry.txt` — one sentence,
129 characters.

## The line

> I brought my passport instead of my work badge and only noticed when the guard at 400 Madison asked if I was fleeing the country.

Setup mismatch (passport vs work badge) → payoff from a named guard at a
named address (400 Madison) who escalates the mix-up into an accusation.
Fresh, specific, plausible on second glance, and it lands in one sentence.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` assembles the line from two named parts and checks the house
gate before writing: UTF-8, 1–140 characters, one line, one sentence.

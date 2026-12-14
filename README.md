# The Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/akdeaso/late-excuse-silverqueen/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/akdeaso/late-excuse-silverqueen/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

Entry for the [make.fun](https://make.fun) bounty
[The Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9):
one line, the excuse you would actually send when running behind.

## The line

> Sorry, I watched Mrs. Ito's stall 'for a minute' at 8:10 — sold three melons and made change before she came back.

One small social trap: you cannot abandon the stall, so the minute
becomes a shift. A named cause, an exact time, and the consequence
in the last clause — the melons sold.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.
Before writing it validates the text: non-empty, a single line, no
control characters, and within the bounty gate of 1-140 characters.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

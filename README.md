# The Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/akdeaso/late-excuse-silverqueen/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/akdeaso/late-excuse-silverqueen/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

An entry for the make.fun mini bounty
[The Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9).

## The line

> Sorry, I watched Mrs. Ito's stall 'for a minute' at 8:10 — sold three melons and made change before she came back.

## Why it is funny

The excuse is a social trap, not a mishap. Agreeing to watch someone's
market stall "for a minute" sounds harmless, but once the owner walks
away there is no polite exit: leaving means abandoning another person's
stock and cash box. So the speaker stays, customers arrive, and a favour
quietly turns into a shift.

Two details sell it. The exact time, 8:10, makes the story sound
remembered rather than invented on the spot. And the consequence is
counted instead of claimed — three melons sold, change made — which is
the kind of specific, slightly proud detail nobody adds to a lie. The
speaker was not careless or lazy; they were briefly and unwillingly a
shopkeeper, and that is a much better reason to be late than traffic.

## How it works

`main.py` holds the line in a single `ENTRY` constant and validates it
before writing anything: it must be non-empty, exactly one line, free of
control characters, trimmed of edge whitespace, single-spaced, keep its
em dash, and stay within 140 characters. The validated line is then
written, with one trailing newline, to `entry.txt` inside the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to
`/output` when that variable is not set. Standard library only.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-excuse-out python3 main.py
cat /tmp/late-excuse-out/entry.txt
```

Expected output is the single line quoted above.

# Bitcoin Next Friday: One Number, One Reason

[![make.fun contest](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/yeshen18260843523-arch/makefun-bitcoin-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/yeshen18260843523-arch/makefun-bitcoin-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

A free one-line entry for the make.fun contest "Bitcoin Next Friday: One Number, One Reason" ($10 prize). The program validates the sentence and writes it as the contest entry.

## Entry

> Bitcoin closes next Friday at $48,400 — a $47,440 double bottom and thin December books let one spot-ETF inflow day squeeze shorts back through $48,288.

## Run

```sh
python3 main.py
```

The script writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, after validating length and single-line format. It also prints the sentence to stdout for a quick verification.

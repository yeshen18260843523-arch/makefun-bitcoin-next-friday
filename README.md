# Bitcoin Next Friday: One Number, One Reason

[![make.fun contest](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/yeshen18260843523-arch/makefun-bitcoin-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/yeshen18260843523-arch/makefun-bitcoin-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

A free one-line entry for the $10 make.fun contest asking for a single Bitcoin price call for next Friday, backed by one reason.

## Entry

> Bitcoin closes next Friday at $49,850 — ETF inflows returning after a six-week outflow streak meet thin December liquidity above $48,288, forcing short covering into the weekend.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, and prints it to stdout. Before writing, `validate()` checks the line is non-empty, single-line, at most 199 characters, and still contains the `$49,850` call and the words `next Friday`. Standard library only; no dependencies, and `python3 -O main.py` behaves identically.

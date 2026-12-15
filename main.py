#!/usr/bin/env python3
"""A lower-highs call for Bitcoin into next Friday.

The tape behind this line, as I read it on the morning of
2026-12-16: price first flushed down to $43,675, then managed
only a feeble rebound toward roughly $45,373 (Finnhub BTC/USDT,
about 06:25 CST).  That bounce never reclaimed the $45,740 prior
daily close, which tells me sellers are still stepping in earlier
on each push.  With December books running thin, there is not
much bid depth to absorb another leg of profit-taking, so I
expect the sequence of lower highs to stay in control and drag
the Friday close a little under spot, to $44,620.
"""

import os

# The single sentence this entry ships.  Kept as one literal so the
# exact figure and the reasoning travel together, with no chance of
# a formatting step quietly rewriting either half.
WEAK_BOUNCE_CALL = (
    "Bitcoin closes next Friday at $44,620 — the $43,675 flush only "
    "bought a weak bounce under the $45,740 prior close, so thin "
    "December bids leave lower highs in charge into the weekend."
)

# Levels the reasoning leans on; the guard below makes sure the
# sentence still cites the flush low and the unreclaimed close.
FLUSH_LOW_MARKER = "$43,675"
PRIOR_CLOSE_MARKER = "$45,740"
TARGET_MARKER = "$44,620"


def guard_lower_highs_line(candidate):
    """Reject any draft that drifts away from the intended call.

    Each check raises explicitly rather than asserting, so the
    protection survives an optimised interpreter run.
    """
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must stay on a single line")
    if not 120 <= len(candidate) <= 260:
        raise ValueError(f"entry length out of bounds: {len(candidate)}")
    opening = "Bitcoin closes next Friday at $"
    if not candidate.startswith(opening):
        raise ValueError("entry must open with the Friday close call")
    if TARGET_MARKER not in candidate:
        raise ValueError("entry lost its $44,620 target figure")
    supporting = [FLUSH_LOW_MARKER, PRIOR_CLOSE_MARKER]
    cited = [level for level in supporting if level in candidate]
    if len(cited) < 1:
        raise ValueError("entry needs at least one supporting level")
    if not candidate.endswith("."):
        raise ValueError("entry must finish with a full stop")
    if candidate.count("$") < 2:
        raise ValueError("entry should quote target plus context levels")
    # The whole thesis lives in two phrases; if a future edit drops
    # either the feeble rebound or the descending peaks, the line
    # no longer argues what the number assumes.
    for thesis_phrase in ("weak bounce", "lower highs"):
        if thesis_phrase not in candidate:
            raise ValueError(f"entry lost its thesis phrase: {thesis_phrase}")
    return candidate


def stash_entry_for_judges(line):
    """Write the line to /output/entry.txt, tolerating a locked /output.

    The file gets the sentence and nothing else — no trailing
    newline — because the judge reads the whole file as the entry.
    If the directory cannot be created or written, we swallow that
    specific failure and let stdout carry the result instead.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(line)
    except OSError:
        pass


def main():
    vetted = guard_lower_highs_line(WEAK_BOUNCE_CALL)
    stash_entry_for_judges(vetted)
    print(vetted)


if __name__ == "__main__":
    main()

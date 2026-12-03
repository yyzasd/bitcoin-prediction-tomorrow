#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast to $MAKEFUN_OUTPUT_DIR/entry.txt:
a specific BTC price in US dollars for the close of 6 December 2026
(the day after entries close), plus a sentence of reasoning behind it.

Price context used (checked 2026-12-03 ~15:14 UTC, Gate public ticker and
CoinGecko public price): BTC ~$52,800-$53,070, down ~11% in 24h, 24h range
$50,853-$60,189. The call: a partial bounce to $55,000 — the flush cleared
leveraged longs and left the market oversold, so dip buyers lift it
part-way back, but the broken $60,000 level now caps rallies.
"""

import os

# Bounty gate: the entry must be UTF-8 text of 1 to 280 characters.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 280

# Deterministic by construction: the entry is a fixed string, there is no
# randomness, no clock or input read, and no network access, so every run
# writes byte-identical output.
ENTRY = (
    "Bitcoin closes 6 December 2026 at $55,000. Today's 11% flush to "
    "$50,853 cleared leveraged longs and left it oversold, so dip buyers "
    "lift it part-way back \u2014 but broken $60,000 now caps rallies, "
    "keeping the recovery near $55,000. Wrong if it closes below $50,800."
)

# Why $55,000, over the other candidates:
# - $50,000 (continued slide): the flush is real, but calling a fresh low
#   after an 11% one-day drop chases momentum at the most oversold point;
#   the $50,853 low held intraday and dip buyers have a reason to step in.
# - $60,000 (full recovery): ignores that $60,000 just broke and flips from
#   support to resistance; a V-shaped reclaim in three days needs a
#   catalyst the tape does not show.
# - $55,000 (partial bounce): sits halfway between the $50,853 low and the
#   broken $60,000 level, matching the cause-to-price chain — oversold
#   bounce, capped by former support. A definite number with a falsifier
#   (a close below $50,800 breaks the low and kills the call).


def validate(entry: str) -> str:
    """Check the entry against the bounty gate before it is written.

    The gate is a plain character count on the Python string (not bytes):
    at least MIN_ENTRY_CHARS and at most MAX_ENTRY_CHARS characters, with
    no leading or trailing whitespace. Returns the entry unchanged so the
    caller can pass the validated value straight on to the writer.
    """
    assert MIN_ENTRY_CHARS <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry is {len(entry)} chars, must be "
        f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
    )
    assert entry == entry.strip() and entry, "entry must not be blank or padded"
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    # The file holds exactly the validated entry: one forecast, no header
    # or trailing newline, so the on-disk bytes are the 261-char string
    # the gate counted — nothing added, nothing trimmed.
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == entry, "entry.txt does not match ENTRY"
    os.chmod(path, 0o644)
    print(f"wrote {len(entry)} chars to {path}")


if __name__ == "__main__":
    main()

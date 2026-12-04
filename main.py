#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Writes one forecast to /output/entry.txt: a specific BTC/USD price for
21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind it,
280 characters or fewer.

Candidates were sparred against the published judge brief (price +
timing + reason first, then a definite single number, then concrete
drivers and levels, then a clear path from evidence to the number, then
risk handling and tight writing). The winning case derives its number
arithmetically: BTC flushed $59,300 to $50,800 on US quantum-warning
liquidations, and a 38.2% retrace of that $8,500 leg lands at $54,047
($50,800 + 0.382 * $8,500 = $54,047 exactly). Losing $50,800 voids it.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# Draft candidates considered, in sparring order. Each is a complete
# forecast: one price for the stated hour plus its reasoning.
CANDIDATES = (
    "$53,400 at 21:00 WIB (14:00 UTC) on 5 December 2026. After the "
    "drop to $50,800, BTC bases near $52,800 into a thin weekend; no "
    "fresh catalyst, so it grinds slightly higher. Risk: a new low "
    "under $50,800 breaks the base.",
    "$49,600 at 21:00 WIB (14:00 UTC) on 5 December 2026. Exchange "
    "inflows of 67,848 BTC after the quantum-warning selloff show "
    "holders still distributing; losing $50,800 opens $49,600. "
    "Risk: reclaiming $55,000 voids it.",
    "$56,200 at 21:00 WIB (14:00 UTC) on 5 December 2026. $2.6B of "
    "liquidations flushed leverage into $50,800; a short squeeze "
    "reclaims half the $59,300-to-$50,800 leg and overshoots to "
    "$56,200. Risk: stalling under $55,000 voids it.",
    "$52,760 at 21:00 WIB (14:00 UTC) on 5 December 2026. BTC closed "
    "3 Dec at $52,760 after the flush; with the shock priced in, it "
    "holds that level into the weekend. Risk: a break of $50,800 or "
    "$55,000 voids it.",
)

# The submitted forecast: the retrace case, tightened after sparring
# (the second target price was cut so the call stays one definite
# number, and the leg size is stated so the arithmetic is checkable).
ENTRY = (
    "$54,047 at 21:00 WIB (14:00 UTC) on 5 December 2026. BTC flushed "
    "$59,300 to $50,800 on US quantum-warning liquidations ($2.6B); "
    "forced selling spent, a 38.2% retrace of that $8,500 leg lands "
    "at $54,047. Risk: losing $50,800 voids it."
)

MAX_CHARS = 280


def validate(text):
    """Check the assembled entry against the gate.

    The gate has two parts: the entry must carry actual words (not
    just white space) and it must fit the 1-280 character window.
    Both are checked against locals computed up front so the failure
    messages can quote the exact length that tripped the limit.
    """
    stripped = text.strip()
    length = len(text)
    if not stripped:
        raise SystemExit("entry must not be only white space")
    if length < 1 or length > MAX_CHARS:
        raise SystemExit("entry must be 1-280 characters, got %d" % length)


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

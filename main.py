#!/usr/bin/env python3
"""TomorrowBTC — BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's Bitcoin price call to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``).

The call is researched from live market data on 2026-12-08 and rendered
from structured fields so the program always emits exactly one coherent
two-sentence call: a committed direction with a price target, the single
key catalyst with its mechanism, and an exact, checkable invalidation
level. Standard library only; no network access at run time.
"""

import os
import re
import sys

# --- The call (researched 2026-12-08, for tomorrow, 2026-12-09) --------
# Market facts behind it:
#   * BTC ~$47,400, up ~2% on the day, rebounding ~19% from Saturday's
#     $40,800 low (weakest in nearly three years).
#   * The sell-off was driven by the NSA's post-quantum warning (Dec 2)
#     and AI encryption-break rumors; Anthropic and OpenAI jointly
#     stated on Saturday that the findings pose no immediate threat,
#     which unwound the panic and triggered the oversold bounce
#     (14-day RSI had fallen below 20).
#   * Wednesday 2026-12-09 is FOMC day: a 25 bp hike is unanimously
#     expected (CME FedWatch), so it is fully priced in.
#   * Key levels: $50,000 is the bullish trigger / round-number
#     resistance; $45,000 is the near-term support floor.
CALL = {
    "direction": "rallies to $50,000",
    "catalyst": (
        "Wednesday's FOMC decision delivers the fully priced-in "
        "25-basis-point hike, clearing the week's last overhang while "
        "oversold dip-buyers keep chasing the rebound off Saturday's "
        "$40,800 low"
    ),
    "invalidation": "BTC closes below $45,000",
}

MAX_CHARS = 400


def render_call(call):
    """Render the two-sentence call from its structured fields."""
    first = "Tomorrow BTC {} as {}.".format(call["direction"], call["catalyst"])
    second = "The call is dead if {}.".format(call["invalidation"])
    return first + " " + second


def validate(text):
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("call is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("call is %d chars, over the 400-char cap" % len(text))
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if len(sentences) not in (1, 2):
        raise ValueError("call must be one or two sentences, got %d" % len(sentences))
    for required in ("Tomorrow", "BTC", "$50,000", "$45,000"):
        if required not in text:
            raise ValueError("call is missing required element: %s" % required)
    # Sanity: for a bullish call the invalidation level must sit below
    # the target and below the reference price (~$47,400 on 2026-12-08).
    prices = [int(p.replace(",", "")) for p in re.findall(r"\$([\d,]+)", text)]
    if len(prices) < 2 or prices[-1] >= prices[0]:
        raise ValueError("invalidation must be below the target price")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate(render_call(CALL))
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the leaderboard tie-break favours fewer bytes.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("Wrote %s (%d chars)" % (path, len(text)))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

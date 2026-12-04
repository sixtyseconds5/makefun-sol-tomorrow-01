#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one short SOL price call for Friday 5 December 2026 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic by design: market data was fetched live during the build
and baked in as constants below. No network access, no clock reads,
no randomness at runtime, so repeated runs produce byte-identical output.

Market snapshot baked in (fetched 2026-12-04 ~18:15 WIB / ~11:15 UTC):
  Source: CoinGecko free public API (simple/price + 7-day market_chart)
  - SOL spot: $66.75, +3.80% in 24h, 24h volume ~$7.45B
  - 7-day range: low $63.20 (3 Dec flush), high $73.87
  - Context: sharp sell-off on 3 Dec from ~$70.46 to ~$64.11, then a
    strong rebound off the $63.20 low, recovering toward $70.
"""

import os

# --- Baked-in market data (2026-12-04 ~11:15 UTC, CoinGecko) ---
SOL_SPOT_USD = 66.75
SOL_CHANGE_24H_PCT = 3.80
SOL_VOLUME_24H_USD = 7_450_000_000
SOL_LOW_7D_USD = 63.20
SOL_HIGH_7D_USD = 73.87
TARGET_LOW_USD = 69
TARGET_HIGH_USD = 70
INVALIDATION_USD = 63.20

ENTRY_TEXT = (
    "SOL closes Friday near $69-$70 as the sharp rebound off the $63.20 "
    "Dec 3 low extends, with +3.8% momentum and heavy $7.4B 24h volume "
    "backing a recovery toward the $70 level. "
    "Call is wrong if SOL closes below $63.20, the 7-day low."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    print(f"Wrote {path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()

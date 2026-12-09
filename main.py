#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Writes a single sharp ETH call for the next trading day (10 Dec 2026)
to /output/entry.txt.

Anchor: ETH $1,431.90 (CoinGecko, 2026-12-09 07:23 WIB).
Direction: DOWN. Catalyst: spot ETH ETFs record net outflows.
Invalidation: one exact price above the anchor, $1,478.00.
"""

from pathlib import Path

ENTRY = (
    "ETH falls tomorrow as spot ETH ETFs record net outflows, "
    "pushing price toward $1,380. "
    "Wrong if ETH trades above $1,478.00."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-240 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is only whitespace"
    output_dir = (
        Path("/output")
        if Path("/output").is_dir()
        else Path(__file__).resolve().parent / "output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY.encode('utf-8'))} bytes to {target}")


if __name__ == "__main__":
    main()

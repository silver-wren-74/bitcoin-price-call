#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one forecast text (max 280 chars) to /output/entry.txt:
a specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the case for that number.
"""

import os

FORECAST = (
    "BTC/USD: $54,200 at 21:00 WIB (14:00 UTC), 5 Dec 2026. The NSA quantum "
    "warning flushed $2.64B into a $50,730 low; price bases 51.8-53.2k. "
    "Short-covering reclaims realized price $52,884 but stalls under the "
    "$55,501 breakdown floor. If $50,730 breaks, void - $48,000 next."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()

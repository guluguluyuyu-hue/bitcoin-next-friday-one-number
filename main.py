"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes a single exact BTC USD price call for Friday 2026-12-18 with one
concrete positioning/liquidity reason to /output/entry.txt.
"""

import os

ENTRY = (
    "BTC $94,720 on Fri Dec 18: heavy $95k call open interest expiring "
    "that day pins dealer hedging to the strike, and thin year-end "
    "liquidity caps any break."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

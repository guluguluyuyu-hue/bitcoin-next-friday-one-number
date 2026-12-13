"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes a single exact BTC USD price call for Friday 2026-12-18 with one
concrete positioning/liquidity reason to /output/entry.txt.

Gate contract (enforced in main() before writing): exactly one line of
1-160 characters containing exactly one exact comma-grouped dollar price
(e.g. $94,720 — strike shorthand like $95k in the reason does not count as
a second call) and no range or hedging language, so the entry can never
drift into a vague band instead of one falsifiable number.
"""

import os
import re

ENTRY = (
    "BTC $94,720 on Fri Dec 18: heavy $95k call open interest expiring "
    "that day pins dealer hedging to the strike, and thin year-end "
    "liquidity caps any break."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    exact_prices = re.findall(r"\$\d{1,3}(?:,\d{3})+\b", ENTRY)
    assert len(exact_prices) == 1, (
        f"entry must contain exactly one exact $ price, got {exact_prices}"
    )
    lowered = ENTRY.lower()
    for word in ("between", "range", "around", "about", "approximately",
                 "roughly", "maybe", "could be", "~"):
        assert word not in lowered, f"entry must not hedge/range: {word!r}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

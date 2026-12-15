#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one single line (at most 160 characters) to /output/entry.txt:
one exact Bitcoin USD price for Friday 18 December 2026 and the single
concrete reason behind it — quarterly options expiry pinning spot near
max-pain while dealer gamma hedging and thin holiday liquidity cap
any breakout.
"""

import os

ENTRY = (
    "BTC Fri 18 Dec: $98,250 — quarterly options expiry pins spot "
    "near max-pain as dealer gamma hedging and thin holiday "
    "liquidity cap any breakout."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-160 chars, exactly one line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build the entry text for the Daily Solana Research Formula bounty.

Assembles the entry from segments, validates it, and writes it to
/output/entry.txt as a single line with no trailing newline.
"""

import hashlib
import os

SEGMENTS = (
    "06:55 UTC daily. 1) Pull: CoinGecko SOL/USD + 24h volume; ",
    "Helius + Solscan tx count, active wallets, new mints; ",
    "Santiment social volume; Binance + Drift funding; ",
    "Dune TVL + DEX volume; Jupiter quote slippage. ",
    "2) Score 0-100: momentum 30, on-chain 30, sentiment 20, risk 20; ",
    "Claude: 3-bullet digest. ",
    "3) Act only if score moves >=15 or crosses 65/35. ",
    "4) Alert: >=65 Telegram #sol-long + PagerDuty; <=35 #sol-risk; ",
    "else log only. ",
    "Dedup: same signal once per 6h; 30m cooldown after any alert. ",
    "5) Failsafe: feed stale >10m -> retry twice, then page DATA STALE, ",
    "freeze alerts. Sunday runs unchanged.",
)

OUT_PATH = "/output/entry.txt"


def validate(text):
    """Entry must be 1-600 chars and not pure whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 600):
        raise ValueError("entry must be 1-600 chars, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be pure whitespace")
    return text


def build_entry():
    """Concatenate segments one by one, then validate."""
    text = ""
    for seg in SEGMENTS:
        text += seg
    return validate(text)


def main():
    entry = build_entry()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    data = entry.encode("utf-8")
    print("chars: %d" % len(entry))
    print("bytes: %d" % len(data))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()

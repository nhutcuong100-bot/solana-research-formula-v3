#!/usr/bin/env python3
"""Daily Solana research formula (V3 cost-first): writes the workflow text
to /output/entry.txt. No network access needed."""

import os

TEXT = (
    "1) 06:00 UTC cron pulls CoinGecko SOL price, Helius on-chain activity, "
    "Birdeye DEX volume, Santiment sentiment. "
    "2) Volatility sets cadence: |24h move|<2% poll 4h, 2-5% hourly, >5% every 15min. "
    "3) Claude Sonnet scores each signal 0-10; only >=7 proceeds. "
    "4) Alert on >=8% move or volume 3x 7d avg: PagerDuty + Telegram #sol-alerts; "
    "fingerprint SHA256(signal+day) dedups 24h, max 3 alerts/day. "
    "5) Daily cost cap $5: at 80% downgrade Sonnet to Haiku, at 100% pause model calls; "
    "cache 15min, 429 backoff 2^n s x3; data stale >30min flags STALE on every brief "
    "and pages on-call, never silent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

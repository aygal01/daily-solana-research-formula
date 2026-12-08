"""The Daily Solana Research Formula.

Writes one compact daily research loop (1-600 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints it.
Python 3.13, standard library only, no network, fully deterministic.
"""

import os

FORMULA = (
    "SOL-DAILY 06:00 UTC: 1) COLLECT via Helius RPC, Birdeye, DefiLlama, "
    "Santiment: SOL price, 24h vol, new pairs, whale transfers >$50k, TVL, "
    "social mentions; gpt-4o-mini tags sentiment. 2) SCORE: alert only if "
    "2+ align \u2014 vol \u22653x 7d median, liquidity \u2265$100k, whale "
    "net-in \u2265$50k/h, TVL +5%/24h. 3) ALERT: P1 Telegram instant, P2 "
    "digest 18:00; dedup 6h per token+signal; max 5/day; volatile day: P1 "
    "only. 4) ARCHIVE SQLite, Friday self-grade. STALE >10min or 2 failed "
    "fetches \u2192 DATA STALE, no alerts; retry 3x backoff 30s; 429 pause "
    "60s; cache Helius, 1 Birdeye call/min."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()

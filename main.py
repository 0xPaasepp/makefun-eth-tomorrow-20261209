"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH call for the next trading day (2026-12-10)
to /output/entry.txt and prints it to stdout.

Call grounded on the live ETH price on 2026-12-09: ~$1,433
(CoinGlass $1,432.9, Finnhub $1,435.63; 24h range $1,406-$1,467;
down ~14% over 7 days; daily RSI 29, oversold).
"""

import os

CALL = (
    "ETH bounces to $1,500 tomorrow as an oversold RSI of 29 "
    "triggers a relief rally after a 14% weekly slide. "
    "The call is dead if ETH closes below $1,407."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()

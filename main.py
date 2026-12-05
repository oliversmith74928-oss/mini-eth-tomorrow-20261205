"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for tomorrow (2026-12-07) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "ETH closes Monday near $1,450, up from ~$1,325. The Dec 5 flush to "
    "$1,243 cleared the leveraged longs \u2014 a record $3.76B of positions "
    "liquidated Dec 4 and ETH fell 19% in two days \u2014 so the forced "
    "seller is gone while spot holders have not sold. With BTC stabilizing "
    "near $43,000 after its own flash crash, ETH's ~1.5x beta to BTC does "
    "the lifting on any relief bounce. Wrong if ETH closes below $1,243, "
    "the Dec 5 low: new lows mean forced selling is not done."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

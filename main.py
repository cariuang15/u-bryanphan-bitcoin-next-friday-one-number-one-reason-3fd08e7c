"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (148 chars, within the 1-160 gate) to /output/entry.txt:
an exact BTC USD call for Friday 18 Dec 2026 with a single concrete reason.
Basis at build time (Sun 13 Dec 2026): BTC spot $47,790 (CoinGecko),
+0.8% in 24h, pressing toward the round $50k level where shorts are
crowded; the Dec 18 monthly options expiry lands in thin pre-holiday
liquidity, so short covering can squeeze price toward $49k by Friday.
"""
import os

ENTRY = (
    "BTC $49,180 on Friday Dec 18: crowded shorts under $50k meet "
    "Dec 18 monthly options expiry, so thin holiday liquidity turns "
    "covering into a squeeze."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

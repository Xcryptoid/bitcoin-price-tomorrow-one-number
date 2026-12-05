"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The call: one exact Bitcoin price in USD for the Binance BTC/USDT daily
close at 00:00 UTC on 7 December 2026, plus one sentence of reasoning.
"""

import os

ENTRY = (
    "$44,800. The bounce off the $40,833 capitulation low stalls under "
    "the $45,500 breakdown level from 4 December, where sellers defend "
    "the level."
)

# Market grounding (Binance BTC/USDT, checked live 5 Dec 2026 ~17:10 UTC):
# - Price then: ~$43,145. 5 Dec candle: open $50,625, high $50,841,
#   low $40,833 (lowest since Jan 2024), -14.8% on the day.
# - 4 Dec candle: open $52,853, high $53,638, low $42,000, close $45,500.
# - 3 Dec close: $52,853. The call ($44,800) sits just under the $45,500
#   breakdown level: the bounce off the $40,833 low is real, but sellers
#   defend the level the market broke down from, so the 6 Dec daily close
#   (00:00 UTC 7 Dec) lands a little below it rather than reclaiming it.


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside gate 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()

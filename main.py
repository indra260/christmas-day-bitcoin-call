"""Christmas Day Bitcoin Call: deterministic text entry writer.

Writes the forecast to /output/entry.txt when the grader output
directory exists, otherwise to ./output/entry.txt for local runs.
Python 3 standard library only; no network, no randomness.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin fell from about $74,800 on 8 Nov to about $47,200 on 7 Dec, "
    "down 37% in a month and 47% year to date, after a $40,953 weekend "
    "low, lowest since Jan 2024, on AI-encryption fears. The 6-7% rebound "
    "on 7 Dec suggests forced selling is easing and shorts are covering, "
    "but the downtrend and year-end tax-loss selling still cap rallies, "
    "while window dressing may cushion dips. Supply will not decide this: "
    "at 3.125 BTC per block, about 450 BTC/day, or roughly 8,100 BTC by "
    "25 Dec, against 20.12M circulating. Thin holiday liquidity should "
    "widen swings, not set direction. I assume no new macro/encryption "
    "shock or forced liquidation. A close below $40,953 or above $58,000 "
    "would "
    "prove this wrong. Christmas Day 2026 call: $52,000, range "
    "$45,000-$58,000, confidence 55%."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-800 gate")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

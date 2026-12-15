"""Write one exact Bitcoin call for Friday, December 18, 2026."""

from pathlib import Path

# Spot was near $45.8k on Dec 15 after a failed $50k retest. The flow
# signal that matters is the reversal inside last week: a $571m ETF
# inflow week, then $238m pulled Thu-Fri once the Fed had hiked.
LINE = (
    "BTC $44,920 on Fri, Dec 18: the Fed's 25bp Dec 9 hike flipped "
    "ETFs back to selling ($238m out Thu-Fri), burying last week's "
    "$571m inflow head-fake."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

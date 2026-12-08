#!/usr/bin/env python3
"""Write one line: our call for Solana's lowest USD price over the next 24 hours."""

import os
from pathlib import Path

# Market snapshot taken on 2026-12-08 ~14:20 UTC (Binance SOLUSDT).
SPOT = 59.82
LOW_24H = 58.68
HIGH_24H = 60.67
WEEK_OPEN = 72.49
TARGET_LOW = 56.80

MAX_CHARS = 180


def week_change_pct() -> float:
    """Percent change from this week's open to the current spot."""
    return (SPOT - WEEK_OPEN) / WEEK_OPEN * 100.0


def compose_line() -> str:
    """Assemble the call: exact target first, then the evidence, then the read."""
    drawdown = f"{week_change_pct():.1f}%"
    return (
        f"SOL 24h low ${TARGET_LOW:.2f} \u2014 {LOW_24H:.2f} cracks as "
        f"{HIGH_24H:.2f} rejects the bounce and a {drawdown} week leaves every rally a sell."
    )


def validate_line(line: str) -> None:
    """Hold the text to the gate: 1-180 chars, one line, something to read."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    line = compose_line()
    validate_line(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(line, encoding="utf-8")
    path.chmod(0o644)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()

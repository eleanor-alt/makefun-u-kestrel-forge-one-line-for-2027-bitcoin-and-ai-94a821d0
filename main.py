#!/usr/bin/env python3
"""Write one honest, checkable 2027 prediction about Bitcoin and AI agents."""

import os

LINE = (
    "~65% by Dec 2027: AI agents will settle at least 10x more "
    "machine-to-machine payment value in dollar stablecoins than in BTC; "
    "Bitcoin becomes their savings reserve, not their spending coin."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()

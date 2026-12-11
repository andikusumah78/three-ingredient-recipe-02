#!/usr/bin/env python3
"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (<=160 chars) to /output/entry.txt: three cheap ingredients
and the one trick that makes the dish taste like fine dining.
Pure Python 3.13 standard library only.
"""

import os

LINE = (
    "Char cabbage wedges in foaming butter till edges blacken, "
    "then glaze with white miso loosened in hot water till lacquered: "
    "sweet, salty, steakhouse-rich."
)

INGREDIENTS = ("cabbage", "butter", "miso")


def validate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    assert "\n" not in line, "entry must be one line"
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        assert ingredient in lowered, f"missing ingredient: {ingredient}"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

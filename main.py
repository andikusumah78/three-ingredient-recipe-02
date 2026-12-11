#!/usr/bin/env python3
"""Three cheap ingredients, one expensive-tasting plate.

Entry for make.fun's "The 3-Ingredient Home Recipe That Tastes
Expensive". Writes a single line (at most 160 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network,
and every run writes byte-identical output.
"""

import os

# The recipe: cabbage, butter, white miso. The trick that makes it
# taste costly is the hard char plus a glossy miso glaze.
RECIPE = (
    "Char cabbage wedges in foaming butter till edges blacken, "
    "then glaze with white miso loosened in hot water till lacquered: "
    "sweet, salty, steakhouse-rich."
)

THREE_INGREDIENTS = ("cabbage", "butter", "miso")
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    lowered = text.lower()
    missing = [name for name in THREE_INGREDIENTS if name not in lowered]
    if missing:
        raise ValueError("ingredients not named: %s" % ", ".join(missing))
    return text


def main():
    line = check_gate(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

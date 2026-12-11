"""Baccarat Rouge 540 entry: writes the home recipe to /output/entry.txt."""

import os

RECIPE = """Baccarat Rouge 540, at Home: Inspired-By Extrait (10 ml, 20%)

Concentrate, 40 drops (~2 ml). Add in order, swirling after each:
Base: fir balsam 5, cedarwood 5, sugar-cane accord (ethyl maltol) 4, ambroxan 6, oakmoss absolute 3.
Heart: amberwood 6, ambergris tincture 3.
Top: saffron CO2 2, jasmine absolute 6.

Add 8 ml perfumer's alcohol; cap and shake 30 seconds. Macerate 4 weeks in a cool, dark place, shaking gently once a week.

Ready when the alcohol edge is gone and the dry-down turns warm, sweet and woody. Wear 1-2 sprays on pulse points - it is strong. Store in dark glass, cool and dark; use within 12 months.

Materials: aroma chemicals, absolutes and tinctures from a perfumery supplier (Perfumer's Apprentice, Creating Perfume, or any DIY fragrance shop)."""


# The competition gate: the entry must be 1-1000 UTF-8 chars.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def main():
    chars = len(RECIPE)
    if not (GATE_MIN_CHARS <= chars <= GATE_MAX_CHARS):
        raise SystemExit(f"entry is {chars} chars, outside the 1-1000 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

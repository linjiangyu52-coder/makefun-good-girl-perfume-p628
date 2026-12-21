#!/usr/bin/env python3
"""Write a Good Girl-inspired kitchen perfumery recipe to /output/entry.txt.

The batch is 50.00 g at 20% concentrate.  Only the seven public notes
named in the brief are used as scent materials; perfumer's alcohol is
the carrier.  Amounts are checked in code so the printed total can
never drift from the ingredient list.
"""

import os

# (layer, note, grams) -- floral heart is the largest floral block,
# coffee/cacao sit in the middle, and almond/tonka/vanilla form the
# sweet base, with vanilla highest because it reads softest.
INGREDIENTS = [
    ("Base", "vanilla", 2.20),
    ("Base", "tonka bean", 1.40),
    ("Base", "almond", 0.80),
    ("Heart", "tuberose", 1.80),
    ("Heart", "jasmine sambac", 1.60),
    ("Middle", "coffee", 1.20),
    ("Middle", "cacao", 1.00),
]
ALCOHOL_G = 40.00


def build_recipe() -> str:
    concentrate = round(sum(grams for _, _, grams in INGREDIENTS), 2)
    total = round(concentrate + ALCOHOL_G, 2)
    assert concentrate == 10.00, concentrate
    assert total == 50.00, total

    layers = []
    for layer in ("Base", "Heart", "Middle"):
        items = ", ".join(
            f"{note} {grams:.2f} g"
            for item_layer, note, grams in INGREDIENTS
            if item_layer == layer
        )
        layers.append(f"{layer}: {items}")

    recipe = f"""Good Girl, Inspired: Kitchen Perfume - 50.00 g, 20% EDP

Cosmetic-grade materials only, weighed on a 0.01 g scale:
{layers[0]}
{layers[1]}
{layers[2]}
Perfumer's alcohol {ALCOHOL_G:.2f} g
Concentrate {concentrate:.2f} g; total {total:.2f} g.

1. Tare a clean amber bottle. Add base, heart, then middle notes; swirl 1 minute.
2. Cap; macerate 48 hours in a cool, dark cupboard.
3. Add alcohol, shake gently, label/date. Cure 4 weeks total: shake daily in week 1, then twice weekly.
4. If sediment forms, rest 24 hours and filter through an unbleached coffee filter into a spray bottle. Test on paper: almond-coffee opening, white-floral heart, vanilla-tonka-cacao drydown.

Safety: flammable, keep from flames. Follow supplier leave-on limits, especially almond, tonka and florals. Patch-test inner elbow for 24-48 hours; stop if itching, burning or redness. Avoid eyes, broken skin and children; do not ingest.
"""
    assert 1 <= len(recipe) <= 1000, len(recipe)
    return recipe


def main() -> None:
    recipe = build_recipe()
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(recipe)
    print(f"wrote {len(recipe)} characters to {path}")


if __name__ == "__main__":
    main()

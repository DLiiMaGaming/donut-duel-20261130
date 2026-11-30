#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe (make.fun entry).

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Python 3 stdlib only, fully deterministic.
"""

import os

RECIPE = """Soft donuts from 1 kg high-protein flour - pillowy inside, crisp outside, never greasy.

Ingredients: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 15 g salt, 2 eggs (100 g), 500 ml warm milk (35 C), 80 g soft butter.

1. Mix flour, yeast, sugar, salt. Add eggs and milk. Knead 12 min until smooth and elastic, then knead in butter 3 min more. Rest 10 min.
2. First proof: cover, 60-90 min at 28 C, until doubled.
3. Roll 1.5 cm thick, cut 8 cm rings, rest 10 min.
4. Second proof: 30-45 min until puffy and jiggly.
5. Fry at 170-175 C, 60-90 sec per side, until golden. Drain on a wire rack, not paper.

Toppings: (a) Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. (b) Cinnamon sugar: toss hot donuts in 100 g sugar + 2 tsp cinnamon.

Tips: (1) Keep oil at 170-175 C - cooler oil makes donuts greasy. (2) Never rush the proofs - under-proofed donuts stay dense. (3) Pull out at golden brown and cool on a rack, so steam escapes and they stay soft."""

OUTPUT_PATH = "/output/entry.txt"

# The sealed scorer accepts 1-1000 UTF-8 characters, not only whitespace.
# Refuse to write anything outside the gate instead of submitting junk.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 1000


def main() -> None:
    chars = len(RECIPE)
    if not (MIN_ENTRY_CHARS <= chars <= MAX_ENTRY_CHARS) or not RECIPE.strip():
        raise SystemExit(f"recipe is {chars} chars, outside the 1-1000 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

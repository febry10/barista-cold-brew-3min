#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe (<=180 characters) to
/output/entry.txt. The recipe gives exact grams of coffee and water, a
grind cue, a steep time, a dilution ratio and one pro secret against
bitterness, in plain English a beginner can follow twice.

Formula notes:
- 100g coffee to 800g water is a 1:8 ratio, the classic cold brew
  concentrate strength; dilute 1:1 at serving time for a balanced cup.
- Steep for exactly 16 hours: that window extracts sweetness without
  pulling the bitter oils that appear with longer steeping.
"""

import os

MAX_RECIPE_CHARS = 180

# Recipe parts, kept as separate named constants so each step of the
# formula is readable on its own. Together they form the 171-character
# recipe that main() writes to entry.txt.
MIX_STEP = "Mix 100g coarse coffee and 800g cold water in a jar. "
STEEP_STEP = "Steep 16 hours, strain twice, dilute 1:1 with cold water. "
SECRET_STEP = "Secret: stop at 16 hours, longer steeping pulls bitter oils."

RECIPE = MIX_STEP + STEEP_STEP + SECRET_STEP


def main() -> None:
    if len(RECIPE) > MAX_RECIPE_CHARS:
        raise ValueError(
            f"Recipe is {len(RECIPE)} chars, over the {MAX_RECIPE_CHARS} limit"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

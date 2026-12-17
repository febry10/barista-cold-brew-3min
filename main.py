#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe (<=180 characters) to
/output/entry.txt. The recipe gives exact grams of coffee and water, a
grind cue, a steep time, a dilution ratio and one pro secret against
bitterness, in plain English a beginner can follow twice.
"""

import os

RECIPE = (
    "Mix 100g coarse coffee and 800g cold water in a jar. "
    "Steep 16 hours, strain twice, dilute 1:1 with cold water. "
    "Secret: stop at 16 hours, longer steeping pulls bitter oils."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

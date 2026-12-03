"""Fridge-Raid Power Scramble: a 10-minute, high-protein student breakfast.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR /
$OUTPUT_DIR). Pure standard library, deterministic: the same bytes
every run.
"""

import os
import sys

RECIPE = (
    "Fridge-Raid Power Scramble \u2014 10 minutes, 1 pan, ~24 g protein, "
    "about $1.20 a serving.\n"
    "\n"
    "Ingredients: 2 eggs; 1 slice bread; 1/2 cup frozen mixed veg; "
    "2 tbsp grated cheese; 1 tbsp butter or oil; 2 tbsp Greek yogurt; "
    "salt, pepper, pinch of chilli flakes.\n"
    "\n"
    "1. Melt the butter in a pan over medium heat; add the frozen veg "
    "and fry 2 minutes until hot.\n"
    "2. Beat the eggs with salt and pepper, then pour over the veg.\n"
    "3. Stir gently for 2 minutes until just set and creamy; fold in "
    "the cheese.\n"
    "4. Toast the bread while the eggs finish.\n"
    "5. Pile the scramble onto the toast, spoon the yogurt on top, "
    "scatter chilli flakes.\n"
    "6. Eat it straight off the board \u2014 one pan, one fork, no "
    "washing-up pile.\n"
    "\n"
    "Why it works: buttery eggs, salty melted cheese, sweet veg and a "
    "cool yogurt dollop on crisp toast. Eggs and cheese carry the "
    "protein, frozen veg never goes off, and the whole plate costs less "
    "than a coffee."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= 1000:
        sys.exit("entry out of gate: %d chars" % len(RECIPE))
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

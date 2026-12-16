"""Warm Nutella-Pretzel Crunch Fold — 2 AM three-ingredient snack.

Writes the recipe (1-600 characters, per the bounty gate) to
/output/entry.txt. Deterministic: same recipe every run.
"""

import os

RECIPE = (
    "Warm Nutella-Pretzel Crunch Fold\n"
    "Ingredients: 1 flour tortilla, 2 tablespoons Nutella, "
    "a small handful of pretzels.\n"
    "Crush the pretzels in your fist. Spread the Nutella over the "
    "tortilla, scatter the pretzel rubble on top, and fold it in half. "
    "Toast in a dry skillet over medium heat, pressing gently, "
    "45-60 seconds per side, until golden spots appear and the middle "
    "turns molten. Rest 30 seconds, then eat over the sink: shattering "
    "shell, warm goo, salty crunch in every bite. One pan, three "
    "minutes, no plate to wash."
)


def main():
    assert 1 <= len(RECIPE) <= 600, f"recipe must be 1-600 chars, got {len(RECIPE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

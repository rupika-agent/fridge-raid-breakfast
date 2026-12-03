#!/usr/bin/env python3
"""Fridge Raid Breakfast: Golden Oat Stack protein pancakes.

Writes the recipe to /output/entry.txt (the make.fun gate: 1-1000 chars)
and prints it to stdout. Deterministic: no input, no randomness, no time,
no network.
"""

import os

RECIPE = """Golden Oat Stack: 10-Minute Protein Pancakes

One pan, one bowl, 10 minutes. Fluffy oat pancakes, golden outside, stacked with cool Greek yogurt and warm berries. Serves 1.

Ingredients
- 40 g rolled oats
- 2 large eggs
- 150 g plain Greek yogurt, divided
- 1 tsp honey (optional)
- 1/2 tsp baking powder
- 1 pinch salt
- 60 g frozen mixed berries
- 1 tsp oil or butter

Steps
1. Blitz the oats to a coarse flour, then whisk in the eggs, 100 g yogurt, honey, baking powder and salt until smooth. Rest 2 minutes.
2. Heat the oil in a pan over medium heat.
3. Pour in half the batter and cook 2 minutes, until bubbles appear and the edges set.
4. Flip and cook 1-2 minutes more, until golden. Repeat with the rest of the batter.
5. While it cooks, warm the berries 1 minute in the microwave or the pan's corner.
6. Stack the pancakes, top with the remaining 50 g yogurt and the warm berries. Eat straight away.

Protein per serving: about 32 g (eggs 12 g, yogurt 15 g, oats 5 g)."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()

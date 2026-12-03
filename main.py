"""Fridge-Raid Breakfast: writes a 10-minute high-protein student recipe
to /output/entry.txt. Stdlib only, deterministic, no network, no files read."""

import os

ENTRY = """Cheesy Chilli Egg Scramble on Toast

The 10-minute breakfast that tastes like a diner made it: fluffy eggs, melty cheese, sweet peppers and a chilli kick, piled on buttery toast.

Ingredients (1 serving):
- 2 eggs
- 1 slice bread
- 30g grated cheese
- 1/2 pepper or a handful of frozen mixed veg
- 1 tbsp yogurt
- Butter, salt, pepper, chilli flakes

Method:
1. Melt butter in a pan over medium heat; fry the veg for 2 minutes.
2. Beat the eggs with the yogurt, salt and pepper.
3. Pour in, stir gently until just set, then fold in the cheese.
4. Toast the bread, pile the scramble on top, finish with chilli flakes.

Protein: ~28g per serving. One pan, one hob, zero washing-up drama.
Tip: a spoonful of hot sauce or a squeeze of lemon wakes it right up.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

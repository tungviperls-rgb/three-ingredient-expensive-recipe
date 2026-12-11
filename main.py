"""Assemble the three-ingredient recipe from its cooking stages.

The trick that makes three cheap ingredients taste like a $24 plate is
timing, not shopping: brown the butter until its milk solids turn amber
and nutty, then fry the sliced garlic in that hot butter *off* the heat
so it turns sweet and golden instead of bitter and burnt. Tossed through
spaghetti, the brown-butter sauce coats every strand like a Roman
restaurant dish — no cream, cheese, or extra pans required.
"""

import os


def butter_stage():
    """Return the opening stage, where the butter turns amber."""
    quantity_and_time = "Brown 50g butter 3 min "
    flavour_note = "till amber and nutty, "
    return quantity_and_time + flavour_note


def garlic_stage():
    """Return the middle stage, handled away from direct heat."""
    garlic_amount = "fry 3 sliced garlic cloves "
    resting_interval = "30 seconds off the heat, "
    return garlic_amount + resting_interval


def pasta_stage():
    """Return the closing stage, naming the finished plate."""
    tossing_step = "toss with 200g spaghetti boiled 8 min: "
    serving_line = "a $24 Roman plate."
    return tossing_step + serving_line


def build_recipe():
    """Join the three stages in the order they are cooked."""
    stages = [butter_stage(), garlic_stage(), pasta_stage()]
    return "".join(stages)


def save_recipe(recipe_text):
    """Persist the finished recipe as a single terminated line."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(recipe_text + "\n")


def main():
    recipe_text = build_recipe()
    save_recipe(recipe_text)
    print(recipe_text)


if __name__ == "__main__":
    main()

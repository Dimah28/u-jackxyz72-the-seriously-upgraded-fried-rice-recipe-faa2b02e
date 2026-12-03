"""Smoky Kecap Fried Rice — make.fun bounty entry.

Writes the recipe entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to a local "output" directory if the env var is unset).
Python 3 stdlib only; no network access; reads nothing outside the repo.
"""

import os

# The entry below is the full recipe text written verbatim to entry.txt.
ENTRY = (
    "SMOKY KECAP FRIED RICE \u2014 serves 2. Start with 3 cups cold day-old rice.\n"
    "SAUCE: 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp fish sauce, 1 tsp sambal oelek, 1/2 tsp sugar. Mix.\n"
    "Heat 2 tbsp oil in a wok on HIGH until it smokes. Fry 150g diced chicken thigh 3 min until browned; push aside. "
    "Add 3 sliced shallots, 4 minced garlic cloves, 1 sliced red chilli and 1 tsp grated ginger; fry 30 sec. "
    "Pour in 2 beaten eggs; scramble 20 sec. Add rice, press flat, leave 1 min to char. "
    "Pour sauce around the hot edges, toss 2 min. Fold in 1 cup shredded cabbage and 3 sliced spring onions; cook 1 min. "
    "Finish with lime and crispy fried shallots.\n"
    "VARIATIONS: 1) prawns instead of chicken, plus 1 tsp gochujang in the sauce. "
    "2) vegetarian: 150g smoked tofu and 1 tbsp peanut butter whisked into the sauce.\n"
    "TIPS: 1) day-old rice, fridge-cold, keeps grains separate. 2) wok screaming hot, never crowded \u2014 char, don't steam. "
    "3) sauce on the hot edges, never on the rice, so it caramelises instead of soaking."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

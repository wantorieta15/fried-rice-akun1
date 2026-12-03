#!/usr/bin/env python3
"""Write one complete fried rice recipe to /output/entry.txt.

Entry for "The Seriously Upgraded Fried Rice Recipe" (make.fun),
Akun 1 (@walta-exchange). Python standard library only.
"""

import os

ENTRY = "\n".join([
    "GARLIC-BUTTER NASI GORENG (serves 2)",
    "Rice: 2 cups cold day-old jasmine rice. Protein: 200 g diced chicken, 2 eggs. Veg: 80 g carrot, 60 g peas, 60 g spring onion. Aromatics: 4 garlic cloves, 1 tbsp ginger, 2 shallots, 1 chilli.",
    "Sauce: 2 tbsp kecap manis, 1 tbsp light soy, 1 tsp dark soy, 1 tsp fish sauce, 1 tsp sesame oil, 1/2 tsp white pepper.",
    "1) Smoking wok, highest heat 2 min. Fry chicken in 1 tbsp oil 3 min. 2) Melt 2 tbsp butter; fry garlic, ginger, shallots, chilli 1 min. 3) Scramble eggs 45 sec. 4) Add rice; toss 3 min till smoky. 5) Pour sauce round the hot edge, never on rice; toss 2 min. 6) Add chicken, veg; toss 1 min. Rest 1 min.",
    "Variations: A) Sambal terasi: swap kecap manis for 1 tbsp sambal terasi + daun jeruk, top with kerupuk. B) Breakfast: add 50 g sweetcorn, top with a fried egg.",
    "Tips: 1) Cold day-old rice only \u2014 fresh rice clumps. 2) Never crowd the wok; cook in batches. 3) Sauce on the hot edge caramelises; grains stay separate, smoky, never soggy.",
])


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

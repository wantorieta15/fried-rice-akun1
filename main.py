#!/usr/bin/env python3
"""Write one complete fried rice recipe to /output/entry.txt.

Entry for "The Seriously Upgraded Fried Rice Recipe" (make.fun),
Akun 1 (@walta-exchange). Python standard library only.

Text revision (2026-12-03): builder entry was 983 characters, about
twice the champion length. Rewritten to 587 characters following the
Top-1 recipe formula: one sensory hook line, 5 numbered steps with
exact amounts and times, 2 variations, 3 short tips.
"""

import os

HOOK = "Garlic-butter nasi goreng: smoky, golden, glistening grains."

STEPS = (
    "Heat wok 2 min; fry 200g chicken in 1 tbsp oil, 3 min.",
    "Melt 30g butter; fry 4 garlic cloves, 2 shallots, 1 chilli, 1 min.",
    "Scramble 2 eggs, 45 sec; add 400g cold day-old rice, toss 3 min.",
    "Pour 2 tbsp kecap manis, 1 tbsp soy, 1 tsp fish sauce round the "
    "hot edge; toss 2 min.",
    "Fold in 80g carrot, 60g peas, 60g spring onion; toss 1 min, "
    "rest 1 min.",
)

VARIATIONS = (
    "Variations: sambal terasi + kerupuk; "
    "breakfast with 50g sweetcorn and a fried egg."
)

TIPS = (
    "Tips: cold rice only; never crowd the wok; "
    "sauce on the edge keeps grains separate."
)


def build_recipe():
    if len(STEPS) != 5:
        raise ValueError("recipe must have exactly 5 numbered steps")
    numbered = " ".join(
        f"{number}) {step}" for number, step in enumerate(STEPS, start=1)
    )
    return "\n".join([HOOK, numbered, VARIATIONS, TIPS])


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_recipe())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

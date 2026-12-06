#!/usr/bin/env python3
"""Write one Indonesian recipe to /output/entry.txt.

The entry is "Soto Ayam Lamongan": one concrete Indonesian recipe with
ingredients and amounts and clear steps a home cook can follow, inside the
competition gate of 1-1000 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """SOTO AYAM LAMONGAN — Serves 4. Broth: 1 chicken (1.2 kg), 2 L water, 3 lemongrass stalks (bruised), 4 cm galangal, 3 bay leaves, 2 tsp salt. Spice paste: 8 shallots, 4 garlic cloves, 3 cm turmeric, 2 cm ginger, 1 tsp coriander, 1/2 tsp white pepper — blend smooth. Fry the paste in 3 tbsp oil over medium heat for 4 minutes until fragrant and darkened. Add chicken, water and aromatics; simmer 40 minutes until the chicken is tender and the broth golden. Shred the chicken. Serve over 200 g rice vermicelli with bean sprouts, shredded cabbage, a sliced boiled egg, fried shallots, celery and sambal; ladle the steaming broth over. Rich, peppery and bright — squeeze half a lime over the bowl before eating."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Vanilla-Coffee Room Scent (stovetop simmer, room use only)
You need: 500 ml water, 2 tbsp whole coffee beans lightly cracked,
1 tsp vanilla extract, 1 cinnamon stick, 2 strips of orange peel,
and 1 tsp brown sugar.
1. Put everything in a small saucepan and bring just to a bare simmer.
2. Turn to the lowest heat for 20-30 minutes, topping up water as needed; never leave it unattended.
3. Strain, cool, and pour into a small open jar near (not on) a warm radiator for a gentle second release.
Scent: warm vanilla first, then roasted coffee and cinnamon, orange keeping it bright instead of heavy - like the last quiet minute in a cafe before closing."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

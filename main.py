"""Midnight PB&J Crunch Toast — one slice, four pantry staples, five minutes."""

import os

RECIPE = """Midnight PB&J Crunch Toast (5 minutes, just a toaster)
Start: 1 slice thick white sandwich bread.
You need: 1 tbsp peanut butter, 2 tsp strawberry jam, 1 tbsp crushed salted pretzels, 1/8 tsp chili flakes.
1) Toast until deep golden and crisp at the edges.
2) While hot, spread peanut butter edge to edge so it melts glossy into the crumb.
3) Spoon the jam over in a loose swirl; do not spread it flat.
4) Crush pretzels in a bag with a mug, scatter crumbs, dust with chili flakes.
Rest 30 seconds. Eat warm: shattering crust, creamy peanut, bright jam, salty crunch, a slow midnight tingle."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    count = len(text)
    assert 1 <= count <= 600, f"recipe length {count} outside 1-600"
    assert text.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote /output/entry.txt ({count} characters)")


if __name__ == "__main__":
    main()

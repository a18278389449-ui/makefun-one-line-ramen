"""One-line recipe for the perfect bowl of ramen.

The whole recipe is a single sentence, structured in cooking order:
broth (long-simmered pork bones with ginger and garlic), seasoning
(soy and sesame), noodles (springy), then toppings (chashu, a jammy
egg, spring onions and chilli oil). Running this file prints that
one line and nothing else, so the output itself is the recipe.
"""

# Split into broth/seasoning and noodles/toppings so each half can be
# tweaked independently; joined they form the single printed line.
BROTH = "Simmer pork bones 8 hours with ginger and garlic, season with soy and sesame, "
TOPPINGS = "pour over springy noodles, top with chashu, a jammy egg, spring onions and chilli oil."
RECIPE = BROTH + TOPPINGS


def main():
    """Print the one-line recipe."""
    print(RECIPE)


if __name__ == "__main__":
    main()

"""Donut Duel entry: the ring donut I would defend in public.

The whole argument of this recipe is one technique borrowed from Japanese
milk bread: a tangzhong. Cooking a small portion of the flour with milk
into a paste pre-gelatinises its starch, and that paste then holds onto
water through mixing, proofing and frying. The payoff is a crumb that
stays soft and shreddy for hours after the donut leaves the oil, where a
plain enriched dough turns bready and tired within the hour.

Everything else is discipline rather than novelty. Butter goes in last so
the gluten can form before fat coats the flour. The rings proof on
parchment squares so they can slide into the oil without being handled
and deflated. The oil sits at 175 C, hot enough to set the crust and
puff the ring, cool enough that the centre cooks before the outside
darkens. The glaze is brown butter, because plain sugar glaze tastes
like sweetness and nothing else, while browned milk solids taste like
toffee and give the donut a flavour worth remembering.

Running this file writes the recipe to entry.txt in the directory named
by MAKEFUN_OUTPUT_DIR (default /output) and prints it with its length,
so the character gate can be checked at a glance.
"""

import os

# The recipe itself, kept as one constant so the entry text is exactly
# what gets written, printed and counted — no formatting surprises.
RECIPE_TEXT = """Tangzhong Ring Donuts (makes 12)
Tangzhong: whisk 25g bread flour with 125g milk over medium heat to a glossy paste, about 65C. Cool to lukewarm.
Dough: 475g bread flour, 60g sugar, 8g instant yeast, 8g fine salt, a pinch of nutmeg, 2 eggs, 120g warm milk, 1 tsp vanilla, plus all the tangzhong. Knead 5 minutes, then work in 60g soft butter and knead 5 more to a smooth, tacky dough that passes the windowpane test.
Proof covered 60-75 minutes at 26C until doubled. Roll 12mm thick, cut 8cm rings, set each on a parchment square, proof 35-45 minutes until puffy.
Fry in neutral oil at 175C, 45-60 seconds per side, sliding rings in on their parchment, 3 at a time so the oil recovers. A pale ring around the middle means the proof was right. Drain on a rack.
Brown-butter glaze: melt 60g butter until amber and nutty, whisk in 180g powdered sugar, 3-4 tbsp milk, 1 tsp vanilla and a pinch of salt. Dip warm donuts once, let set 10 minutes. The tangzhong keeps them pillowy for hours."""


def main():
    # The harness tells us where the entry belongs; fall back to /output
    # so the script also behaves sensibly when run by hand.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Write exactly the constant, with a single trailing newline so the
    # file is a well-mannered text file on every platform.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE_TEXT + "\n")

    # Print for the human running it, and report the length so an
    # over-long edit is caught immediately rather than at judging.
    print(RECIPE_TEXT)
    print(f"\n[{len(RECIPE_TEXT)} characters, gate is 1-1000]")


if __name__ == "__main__":
    main()

"""Baccarat Rouge 540 home recipe: a short DIY inspired-by blend.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it. The text is 816 characters, inside the competition's
1-1000 character gate. Original blend built from the scent's public notes
only - not a copy of the commercial formula.
"""

import os

TEXT = """BR540 at home - an inspired-by blend, not the commercial formula.
Top: saffron, jasmine. Heart: amberwood, ambergris. Base: fir balsam, cedar, sugar cane, ambroxan, oakmoss.
You need: perfumer's alcohol, a 10 ml amber glass spray bottle, pipettes. Buy aroma materials at Perfumer's Apprentice or Eden Botanicals.
Blend 40 drops (= 2 ml concentrate): saffron absolute 2, jasmine absolute 4, amberwood 6, ambergris tincture 5, fir balsam 5, cedarwood 6, ambroxan 6, oakmoss absolute 1, sugar-cane accord 5.
Add the drops to the alcohol in this order: base notes first, then heart, then top last. Top up with 8 ml perfumer's alcohol for a 20% EDP.
Macerate 4-6 weeks in a cool dark place, shaking once a week, then chill and filter. Apply 2 sprays to warm skin (wrists, neck). Store cool and dark; use within 12 months."""

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, f"recipe is {len(TEXT)} chars, outside the 1-1000 gate"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()

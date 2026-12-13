"""Write a DIY Coco Mademoiselle-inspired perfume recipe to entry.txt.

Pure standard library, deterministic. Reads OUTPUT_DIR (default /output).
"""

import os

RECIPE = """Sunset Riviera — a Coco Mademoiselle-inspired perfume (10 ml rollerball)

You need: a 10 ml rollerball, jojoba oil, and 9 oils — Sicilian orange, bergamot, May rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk.

Drops:
Top — Sicilian orange 4, bergamot 3.
Heart — May rose 2, jasmine 2, lychee 1.
Base — patchouli 2, vetiver 1, vanilla 2, white musk 2.
Top up with jojoba oil to 10 ml.

Method:
1. Add the oils in order — top, heart, base — so the citrus opens bright and the warm base settles last.
2. Cap, roll the bottle between your palms for a minute, then rest it overnight so the notes marry.
3. Dab on wrists, neck, and behind the ears.

Tip: mix it the night before you wear it — a day of rest softens the citrus and lets the vanilla and musk bloom.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

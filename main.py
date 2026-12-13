"""Citrus Rose at Dusk - a DIY perfume recipe inspired by Coco Mademoiselle."""

import os

ENTRY_TEXT = """Citrus Rose at Dusk (inspired-by, not Chanel's formula)
Makes ~30 ml in a dark amber glass spray bottle; ~20 drops/ml.
Add to 24 ml perfumer's alcohol (96%), in this order:
1) Base: 8 drops patchouli, 5 vetiver, 10 vanilla, 8 white musk.
2) Heart: 12 May rose, 10 jasmine, 9 lychee - my twist is lychee-forward, so fruit sparkles through the rose.
3) Top: 18 Sicilian orange, 12 bergamot (bergaptene-free).
Lychee/vanilla/white musk generally fragrance oils; rose/jasmine absolute or fragrance oil. Add 1 ml distilled water. Cap, shake 30 seconds.
Rest 14 days in a dark cupboard, shaking daily week one: citrus softens, rose blooms, base turns warm and powdery.
Patch-test inside elbow, wait 24 hours. Mist wrists and neck once; never rub. Keep from flame, eyes, broken skin.
"""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)
    print(ENTRY_TEXT, end="")

if __name__ == "__main__":
    main()

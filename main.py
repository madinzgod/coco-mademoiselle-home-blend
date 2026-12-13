"""Write a beginner DIY perfume recipe inspired by Coco Mademoiselle."""

import os

RECIPE = (
    "Mademoiselle at Home (10 ml, inspired-by, not a copy): in a small "
    "glass bottle add 6 drops sweet orange, 4 bergamot, 5 rose, 4 jasmine, "
    "2 lychee fragrance oil, 3 patchouli, 2 vetiver, 2 vanilla and 1 white "
    "musk oil; if it smells sharp, add 1 more vanilla, never more patchouli. "
    "Top up with 9 ml perfumer's alcohol, cap and shake gently. "
    "Rest it dark for 7 days, shaking daily, then spray once and wait ten "
    "minutes: citrus first, rose-jasmine heart, clean patchouli drydown. "
    "Patch-test first; keep away from flame and eyes."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()

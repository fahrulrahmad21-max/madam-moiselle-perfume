"""make.fun entry: How to Make Madam Moiselle Perfume.

Writes the entry text to /output/entry.txt.
"""

import os

OPENING = "Madam Moiselle \u2014 at dawn in Grasse, jasmine is picked before the sun steals its scent,"
EXTRACTION = "steeped to draw out its oils,"
BLEND = "blended with rose, sandalwood and vanilla,"
RESTING = "then rested for weeks until the edges soften:"
FINISH = "light at first spray, warm on skin, gone by midnight like a secret kept."

LINE = " ".join([OPENING, EXTRACTION, BLEND, RESTING, FINISH])

MAX_CHARS = 280

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, must be 1-{MAX_CHARS}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

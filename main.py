"""make.fun entry: How to Make Madam Moiselle Perfume.

Writes the entry text to /output/entry.txt.
"""

import os

LINE = (
    "Madam Moiselle \u2014 at dawn in Grasse, jasmine is picked before the sun "
    "steals its scent, steeped to draw out its oils, blended with rose, "
    "sandalwood and vanilla, then rested for weeks until the edges soften: "
    "light at first spray, warm on skin, gone by midnight like a secret kept."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

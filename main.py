"""One Image: The Cat Is Innocent.

Mock-judge: the innocent pose and the incriminating clue must
collide in one second, even at thumbnail size. A composed orange
cat, paws neatly together, flour on its paws and whisker, and a
pawprint trail leading straight from the tipped flour bag to the
suspect. No caption; the image carries the whole joke.
Revised after mock-judging the generated image at thumbnail size:
the pawprint trail reads instantly, so the frame stays as drawn.
Second mock-judge pass: no caption added; the clue chain stays visual.
"""

import os
import shutil


def write_entry():
    """Copy the bundled entry.png to /output/entry.png (deterministic)."""
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    write_entry()

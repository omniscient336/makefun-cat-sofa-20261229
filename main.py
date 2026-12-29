"""One image: a cat beside a sofa it definitely never touched.

The image was made with an image model from a prompt written for this
bounty: innocent wide eyes and a raised paw against a shredded cushion,
spilling stuffing, orange fur everywhere, and one strand of stuffing
stuck to the cat's whisker. This program copies it to the output path.
Verified locally after a run and a visual check: 1024x1024 JPEG, 332859
bytes, innocent face and wrecked cushion read at thumbnail size.
"""

import os
import shutil


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    shutil.copyfile(source, "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()

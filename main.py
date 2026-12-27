"""One image: the cat who definitely didn't."""

import os
import shutil

TITLE = "The Cat Who Definitely Didn't"


def main():
    assert TITLE.strip()
    print(TITLE)
    if os.path.isdir("/output"):
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
        shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()

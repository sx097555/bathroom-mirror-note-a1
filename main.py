"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

# A real morning note: a small kindness first, then a sheepish confession.
NOTE = (
    "Left you the last hot water and the good towel. "
    "I did use your toothpaste again \u2014 think of it as a kiss, but mintier."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()

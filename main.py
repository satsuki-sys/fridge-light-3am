"""The fridge light, on the night shift, files its report."""

import os

LINE = (
    "You mumbled 'just evening the edges' over your sister's cold lasagna; "
    "at breakfast the dog takes the fall — third night running, "
    "and he can't work a fork."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

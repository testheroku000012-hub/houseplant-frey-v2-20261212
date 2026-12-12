"""Leave the houseplant's one-line note in /output/entry.txt."""

import os

NOTE = (
    "Please don't apologise \u2014 since your mother watered me on "
    "4 November, I've kept count in dropped leaves, and we're at nine."
)


def destination() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()

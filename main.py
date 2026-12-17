"""One-line excuse, in the umbrella's own voice."""

import os

LINE = (
    "Sorry, I didn't vanish: one gust flipped me inside-out at the bus stop, "
    "your cousin 'borrowed' me forever, and now I live by his spare tire, "
    "telling it I used to be somebody."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

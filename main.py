"""Write the pillow's midnight text, capped at 140 characters."""

import os

LINE = (
    "u up? I'm memory foam: I remember the drool, the crying, "
    "and the 'u up?' you sent your ex at 11:58."
)

assert 1 <= len(LINE) <= 140
assert LINE.endswith(".")
assert "\n" not in LINE
assert LINE.isascii()


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

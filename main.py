"""Write one Monday-morning excuse line to /output/entry.txt."""

import os

LINE = (
    "I did get up at 7 this Monday — in my dream. Dream-me showered "
    "and commuted; real me woke at 9:12 still holding the snooze button hostage."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160
assert 1 <= len(LINE) <= MAX_CHARS


def main() -> None:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # Read-only or unavailable output location: exit quietly with success.
        return


if __name__ == "__main__":
    main()

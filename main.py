"""Write one Monday-morning excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry — my alarm rang at 7, accepted one snooze as a final offer, "
    "and let Monday start without me; I woke at 9:12 in yesterday's shirt."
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
        # If /output is unavailable locally, print the exact line instead.
        print(LINE)


if __name__ == "__main__":
    main()

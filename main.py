"""Write the printer's one-line excuse for jamming again.

One line of 61 characters, under the 160-character limit,
written to /output/entry.txt exactly as approved.
"""

import os

LINE = "I jam on page 2. Your spelling errors always hurt my rollers."


def main() -> None:
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "one line only"
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

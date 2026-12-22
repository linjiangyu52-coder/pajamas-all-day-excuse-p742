"""Write one funny excuse for wearing pajamas all day.

The competition asks for a program that writes exactly one line
(1 to 200 characters) to /output/entry.txt. This program keeps the
excuse in one place, checks it against the gate rules before writing,
and creates the output directory when it does not exist yet, so the
same file also runs cleanly on a laptop for a quick preview.
"""

import os

EXCUSE = (
    "I'm still in pajamas because my jeans started asking about my "
    "weekend choices at breakfast, and I don't do interrogations "
    "before coffee."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the excuse, then write it as a single line."""
    assert "\n" not in EXCUSE, "the entry must be exactly one line"
    assert 1 <= len(EXCUSE) <= 200, "the entry must be 1-200 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters)")


if __name__ == "__main__":
    main()

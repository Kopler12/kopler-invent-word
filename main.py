"""Write one newly invented English word and its one-line definition.

The entry is a single line of at most 140 characters, written to
/output/entry.txt. It runs in a sandbox with no network.
"""

import os

ENTRY = "Ghostwave \u2014 waving back at someone who was waving at the person behind you."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.replace("\n", " ").strip()
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

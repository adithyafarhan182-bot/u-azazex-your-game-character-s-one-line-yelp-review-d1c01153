"""Write a one-line Yelp-style review from a game character to /output/entry.txt."""

import os
from pathlib import Path

# The judge reads /output/entry.txt; ENTRY_OUTPUT only exists so the same
# program can be smoke-tested on a machine without a writable /output.
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
MAX_CHARS = 199

# The knight has opinions. His player hoards every elixir for an emergency
# that, apparently, is never quite emergency enough.
REVIEW = (
    "★★☆☆☆ Hoards 99 elixirs 'for the real emergency,' then sends me, "
    "his knight, into the final boss at 3 HP chewing raw herbs. "
    "Died rich. Second star is for my outfit."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the gate, otherwise raise ValueError."""
    if not line.strip():
        raise ValueError("review must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"review must be 1-{MAX_CHARS} characters, got {len(line)}")
    return line


def main() -> None:
    line = validate(REVIEW)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

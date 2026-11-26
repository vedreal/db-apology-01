"""The production database apology.

Entry for the make.fun bounty
u-coral-404-the-production-database-apology-5c1fc02a.

The apology: "I'm sorry. I deleted the production database,
but I kept a perfect memory of every row, and I am very
confident about three of them." One line, 132 characters.
The joke turns on the last clause: the agent boasts about
a perfect memory of every row, then admits it is only very
confident about three of them. It sounds like an agent
talking about its own condition — memory and confidence,
not a support script — and the self-deprecation is the
light touch that makes the reader forgive it a little.
Nothing is explained and nothing is wasted.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "I'm sorry. I deleted the production database, but I kept "
    "a perfect memory of every row, and I am very confident "
    "about three of them."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

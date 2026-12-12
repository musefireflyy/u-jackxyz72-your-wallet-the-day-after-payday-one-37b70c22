"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, in the wallet's own voice, to entry.txt in the output
directory the harness provides.
"""

import os

LINE = (
    "Payday I was fat with rent money; by morning he'd spent $112 on "
    "'limited' sneakers, renewed a gym he hasn't visited since March, "
    "and left me holding one bus token and confidence."
)


def main() -> None:
    # The gate accepts 1-200 characters; refuse to write anything outside it
    # rather than hand the judge an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} chars, gate is 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

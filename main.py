"""Gold or Bitcoin: One Line, One Year Out: one line of plain text: pick gold or Bitcoin for one year out, and say why.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one line of plain text: pick gold or Bitcoin for one year out, and say why. The pick is Bitcoin over gold, one year out. The reasoning is the contrast in custody and movement: scarce digital money that moves in minutes versus a shiny rock that needs a vault, a guard, and a forklift.
"""

import os

ENTRY = 'Bitcoin, not gold: a year from now, scarce digital money that moves in minutes beats a shiny rock that needs a vault, a guard, and a forklift.'

assert ENTRY.strip() and "\n" not in ENTRY
# No leading/trailing whitespace: the gate counts every character.
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

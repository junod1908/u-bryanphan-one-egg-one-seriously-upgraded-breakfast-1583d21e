"""One plain egg, one spoon of chili crisp, no other upgrades.

The brief allows exactly one smart addition, so this entry spends
it all on the frying medium itself. Chili crisp is oil, heat, and
crunch in a single spoon: the egg fries in it, the edges blister
and lace where they meet the hot, spiced oil, and the yolk -- left
alone, unflipped, unhurried -- stays jammy in the middle.

Nothing else is added. No cheese, no herbs, no toast to hide
behind. The craving is in the contrast the one addition creates:
shattering, lacy edges against a soft, jammy centre, with chili
heat running through both. That is the whole upgrade, and it
takes one pan and about two minutes.

This program guards that one line, checks it obeys the contest
limits, writes it to /output/entry.txt where the grader collects
it, and echoes it with its character count for a local run. One
egg, one spoon, one pan: breakfast, seriously upgraded.
"""

import os

# The upgrade itself: one egg, one spoon of chili crisp, edges
# that blister and lace, and a yolk that stays jammy.
LINE = (
    "Fry one plain egg in a spoon of chili crisp until its edges "
    "blister and lace and the yolk stays jammy."
)

LIMIT = 180


def check_line(line: str, limit: int) -> int:
    """Return the character count, rejecting anything off-brief."""
    count = len(line)
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= count <= limit:
        raise ValueError(f"line is {count} characters, limit is {limit}")
    return count


def main() -> None:
    count = check_line(LINE, LIMIT)
    # The grader reads /output/entry.txt; create the folder first
    # so a local run behaves exactly like the graded run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE + "\n")
    print(LINE)
    print(f"{count}/{LIMIT} characters")


if __name__ == "__main__":
    main()

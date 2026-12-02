#!/usr/bin/env python3
"""Entry for the make.fun bounty "Pitch a Game in One Line"
(u-shino-pitch-a-game-in-one-line-a0014c57).

Writes the one-line game pitch to /output/entry.txt. The line is
assembled from named parts so each beat of the pitch can be tuned on
its own: the role, the record, the threat, the liar, the temptation.
"""
import os

TITLE = "TASTER"
ROLE = "you're the king's food taster"
RECORD = "291 dinners survived"
THREAT = "one dish is poisoned"
LIAR = "the cook is lying"
TEMPTATION = "dessert is worth dying for"

# The beats after the role, in the order the reader meets them: proof
# the taster is good (the record), tonight's danger (the threat), the
# reason he cannot relax (the liar) and the reason he plays anyway
# (the temptation).
BEATS = [RECORD, THREAT, LIAR]
FINAL_BEAT = TEMPTATION


def build_line():
    middle = ", ".join(BEATS)
    return f"{TITLE}: {ROLE} — {middle}, and {FINAL_BEAT}."


def main():
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

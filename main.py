#!/usr/bin/env python3
"""Entry for make.fun's "One Line, No Mercy: Roast Your Codebase" bounty.

Writes one line -- a roast of a messy codebase that names a specific
flaw and lands as a joke on the first read -- to /output/entry.txt.
"""

import os

# First draft of the line: a load-bearing temporary TODO, a giant
# main.py, and a function nobody dares touch.
# Revised: tighter and sharper -- the weak "has no functions" claim is
# cut, handleStuff() is now buried inside the 3,000-line main.py where
# it belongs, and the line ends on the concrete consequence everyone
# fears: deleting it takes down payroll. Two specific, recognizable
# flaws (the 2019 "temporary" TODO turned load-bearing, and the
# load-bearing handleStuff()) and no filler.
ENTRY = "Your 2019 'temporary' TODO is now load-bearing production, and deleting handleStuff() \u2014 buried in your 3,000-line main.py \u2014 takes down payroll."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

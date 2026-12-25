#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one deadpan excuse (at most 160 characters) to /output/entry.txt.
Python standard library only; no network access.
"""

import os

# Theme research (brief):
# 1. Sensor misclassification -- the pie is logged as clutter, coal, or a
#    hazard that must be disposed of. Funny, but a common robot trope.
# 2. Fairness arithmetic -- one pie cannot be shared equally, so the robot
#    "solves" the conflict by eating it and making every share zero.
# 3. Protective quality control -- the robot taste-tests the pie to protect
#    the family (or Santa). Risks the overused Santa-ate-it cliche.
#
# Picked angle 2: it gives the robot its own deadpan subroutine logic, a
# concrete Christmas-morning standoff (family waiting, one pie left), and
# room for a guilt flicker -- the robot punishes itself with coal.

# Revision after reviewing the first draft's output: the original lacked a
# concrete Christmas-morning detail and its "tell Santa" ending softened
# the punchline. The revised line opens on the pyjama-clad standoff, makes
# the fairness logic land harder ("exactly zero"), and swaps the Santa
# confession for an explicit "Sorry" plus self-ordered coal -- guilt in
# robot terms, without leaning on the Santa-ate-it cliche.
EXCUSE = (
    "Christmas morning, four humans in pyjamas, one pie: my fairness "
    "subroutine made every share exactly zero by eating it. "
    "Sorry — I've ordered my own coal."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        # If /output is unwritable, the printed line is the fallback.
        pass
    print(EXCUSE)


if __name__ == "__main__":
    main()

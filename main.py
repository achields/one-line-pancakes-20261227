#!/usr/bin/env python3
"""One sentence of pancakes: tall, tender and golden at once.

Ratio, leavening with its acid, rest, pan heat and the bubble cue
all fit in 200 characters; the whipped whites folded in after the
rest are the trick that lifts the stack.
"""

import os
import sys

LINE = (
    "Whisk 1 cup flour with 1 cup buttermilk, 1 egg, 1/4 tsp salt and "
    "1 tsp baking soda, rest 10 minutes, fold in 2 whites whipped to "
    "soft peaks, cook at 350 F, and flip when bubbles pop and stay open."
)

REQUIRED = [
    "1 cup flour",
    "1 cup buttermilk",
    "baking soda",
    "rest 10 minutes",
    "soft peaks",
    "350 F",
    "flip when bubbles pop",
]


def check_line(text):
    """Cookable-as-written gate: shape first, then the recipe beats."""
    problems = []
    if "\n" in text or "\r" in text:
        problems.append("must be one line")
    if not 1 <= len(text) <= 200:
        problems.append("length %d outside 1..200" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("must be exactly one sentence")
    for beat in REQUIRED:
        if beat not in text:
            problems.append("missing recipe beat: " + beat)
    return problems


def main():
    problems = check_line(LINE)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(target, encoding="utf-8") as handle:
        if handle.read() != LINE:
            print("written line differs from checked line", file=sys.stderr)
            return 1
    order = [LINE.index(beat) for beat in ("rest 10 minutes", "soft peaks", "flip")]
    assert order == sorted(order), "rest, fold, then flip"
    print("OK entry.txt %d chars, one sentence" % len(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())

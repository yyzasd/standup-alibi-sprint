#!/usr/bin/env python3
"""Standup alibi sprint: one excuse for missing standup, in /output/entry.txt.

Entry for make.fun's "Standup Alibi Sprint" bounty. The program holds a
small workshop of candidate excuses, scores each against the judge's brief
-- a one-line excuse for missing the morning standup, an unexpected twist,
a payoff inside the sentence, a specific concrete detail, fresh wording
that reads well out loud -- and writes the best one to /output/entry.txt,
exactly as the competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: is an excuse for missing standup, unexpected twist,
# payoff in one breath, specific and concrete, fresh wording).
# The brief punishes excuses made a hundred times before: the snooze
# button, the traffic, the alarm that never went off.
CANDIDATES = [
    (
        "Missed standup because my cat walked across my laptop, declined "
        "the meeting herself, and has since been promoted to management.",
        "best: a real household culprit, a concrete act on the laptop, "
        "and the promotion lands the payoff inside the sentence",
        (10, 9, 9, 10, 9),
    ),
    (
        "I missed standup because my building's elevator and I had a "
        "performance review, and frankly, it went badly for both of us.",
        "an unexpected turn with a concrete setting, but the payoff "
        "needs the whole sentence to arrive",
        (10, 8, 7, 8, 8),
    ),
    (
        "Missed standup: my smart fridge updated overnight and now "
        "requires a password I set while half asleep in 2021.",
        "specific and vivid, but the excuse is about the fridge, not "
        "the standup, and the joke is a shrug",
        (9, 7, 7, 9, 8),
    ),
    (
        "I missed standup because my dog ate the Wi-Fi router \u2014 not "
        "the cable, the router \u2014 and he has since joined a union.",
        "the escalation is funny, but the dog-ate-my-homework shape is "
        "a hundred years old",
        (10, 7, 8, 8, 6),
    ),
    (
        "Sorry I missed standup \u2014 my alarm and I had a disagreement, "
        "and it won by snoozing me into a parallel timeline where it's "
        "still 2019.",
        "the snooze button is the most-made excuse in the field, and "
        "the timeline gag explains itself",
        (10, 6, 6, 6, 6),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only white space, a single line and a single sentence.
assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.count(".") == 1 and LINE.endswith(".")


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

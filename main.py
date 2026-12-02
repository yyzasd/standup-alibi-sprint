#!/usr/bin/env python3
"""Standup alibi sprint: one excuse for missing standup, in /output/entry.txt.

Entry for make.fun's "Standup Alibi Sprint" bounty. The program keeps a
small workshop of candidate excuses, grades each one against the judge's
brief -- an excuse for missing the morning standup, an unexpected twist, a
payoff that lands inside the sentence, one specific concrete detail, fresh
wording that reads well out loud -- and writes the winner to
/output/entry.txt, exactly as the competition's program/v1 harness expects.

The brief punishes excuses made a hundred times before: the snooze button,
the traffic, the alarm that never went off. The workshop below scores each
draft on the brief's own five points, in order: it excuses missing standup,
it twists, its payoff lands in one breath, it is specific and concrete, and
it reads fresh.
"""

import os

# Drafts: (line, why it grades the way it does, five sub-scores in the
# brief's order). A higher total wins; an earlier draft wins a tie.
DRAFTS = [
    (
        "Missed standup because my standing desk stood up for itself, "
        "filed a complaint with HR about my posture, and now we're both "
        "in mediation until Thursday.",
        "best: the standup pun is the twist itself -- a standing desk "
        "objecting to standup -- HR mediation is a fresh payoff, and the "
        "posture complaint is one concrete detail",
        (10, 10, 9, 10, 10),
    ),
    (
        "Missed standup because my cat walked across my laptop, declined "
        "the meeting herself, and has since been promoted to management.",
        "a real household culprit, a concrete act on the laptop, and the "
        "promotion lands the payoff inside the sentence",
        (10, 9, 9, 10, 9),
    ),
    (
        "I missed standup because my smartwatch detected the meeting and "
        "helpfully scheduled a nap to prepare me for it.",
        "the device trying to help and backfiring is a clean twist with "
        "one concrete gadget, but the payoff is a shrug",
        (10, 9, 9, 9, 9),
    ),
    (
        "Missed standup because my houseplant filed for custody of my "
        "mornings and won, so I'm legally required to water it at 9am.",
        "an absurd legal twist with a concrete chore, but the payoff "
        "needs the whole sentence to arrive",
        (10, 9, 8, 9, 9),
    ),
    (
        "Missed standup because my laptop rebooted after an update, then "
        "asked me to rate the experience before it would let me join.",
        "relatable and concrete, but updates rebooting is a familiar "
        "complaint and the payoff is mild",
        (10, 8, 8, 10, 8),
    ),
]


def score(draft):
    """Add a draft's five sub-scores; ties go to the earlier draft."""
    return sum(draft[2])


WINNER = max(
    DRAFTS,
    key=lambda draft: (score(draft), -DRAFTS.index(draft)),
)
PICK = WINNER[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only white space, a single line and a single sentence.
assert 1 <= len(PICK) <= 180, f"line is {len(PICK)} characters"
assert "\n" not in PICK and PICK.strip() == PICK
assert PICK.count(".") == 1 and PICK.endswith(".")


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PICK)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(PICK)


if __name__ == "__main__":
    main()

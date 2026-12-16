#!/usr/bin/env python3
"""Cat Text at 3 A.M. -- a single deadpan dispatch from the night watch.

The joke is built from four short beats, the way a real text arrives:
an alarm, an absurd claim delivered flat, a status report, and the cat
graciously permitting its human to go back to sleep.
"""

import os

# Beat by beat: wake the human, report the corner's surrender, declare
# the house safe (again -- this is clearly a recurring incident), then
# dismiss the human back to bed.
BEATS = (
    "wake up.",
    "i stared at the corner until it apologized for whatever it did.",
    "house is safe again.",
    "you may resume sleeping.",
)

MESSAGE = " ".join(BEATS)


def destination():
    """Where entry.txt belongs, in the harness's order of preference."""
    chosen = next(
        (os.environ[key] for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
         if os.environ.get(key)),
        "/output",
    )
    return os.path.join(chosen, "entry.txt")


def deliver():
    # Gate guardrails: one line only, and inside the 120-character cap.
    assert "\n" not in MESSAGE
    assert 1 <= len(MESSAGE) <= 120, len(MESSAGE)

    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    deliver()

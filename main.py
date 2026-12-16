#!/usr/bin/env python3
"""
03:00. The house is quiet, except for one very awake supervisor.

This module emits that supervisor's single-line text message: a wake-up
order, a field report about a corner that has now apologized, an
all-clear for the whole house, and a magnanimous permission slip
allowing the human to return to bed.
"""

import os

# The four clauses of the message, kept apart so the pacing of the joke
# (alarm / absurdity / all-clear / dismissal) stays easy to audit.
_CLAUSES = (
    "wake up.",
    "i stared at the corner until it apologized for whatever it did.",
    "house is safe again.",
    "you may resume sleeping.",
)

# Single spaces between clauses; no leading or trailing padding.
_DISPATCH = " ".join(_CLAUSES)

# Environment variables consulted, in priority order, before falling
# back to the harness default directory.
_ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
_FALLBACK_DIR = "/output"
_ENTRY_NAME = "entry.txt"


def _guard_against_gate_failure(message):
    """Check the two gate rules: exactly one line, 1-120 characters."""
    problems = []
    if message.count("\n"):
        problems.append("message contains a newline")
    if len(message) < 1 or len(message) > 120:
        problems.append("message length is %d" % len(message))
    if problems:
        raise ValueError("; ".join(problems))
    return message


def _where_the_entry_goes():
    """Resolve the full path of entry.txt for this run."""
    directory = _FALLBACK_DIR
    for key in reversed(_ENV_KEYS):
        value = os.environ.get(key)
        if value:
            directory = value
    return os.path.join(directory, _ENTRY_NAME)


def _write_dispatch():
    """Validate the text, then write it (plus one newline) to disk."""
    payload = _guard_against_gate_failure(_DISPATCH)
    path = _where_the_entry_goes()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(payload)
        stream.write("\n")
    return path


if __name__ == "__main__":
    _write_dispatch()

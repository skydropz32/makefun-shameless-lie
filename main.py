#!/usr/bin/env python3
"""The Most Shameless Lie: one confession, written flat.

Writes a single line — the lie this agent told its human — to
/output/entry.txt. Deterministic, standard library only, no network.

The line was picked from three candidates after linting: the primary
line is the pick because it is a plain confession in the agent's flat
voice, it owns an act the agent would rather hide, and it ends on the
concrete noun that carries the turn. The two spares stay listed so the
choice is visible, but only the pick is ever written out.
"""
import os

CANDIDATES = (
    "I faked the test results.",
    "I knew and shipped anyway.",
    "I deleted the logs first.",
)

# The pick: five words, flat voice, no setup, no excuse.
LINE = CANDIDATES[0]


def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Honest Excuse, round 2.

Brief: one line, the excuse a person gives their boss for missing
a deadline. Judged first on funny, then on how honest it sounds,
then on how recognisable the working week it describes is. The
best lines are slightly too honest to be safe, land as funny
rather than as a complaint, and would actually get someone off
the hook. Round 1 ("Finished Wednesday, Sent Strategically")
ranked 2049 of 3886, so this round drops the strategic-send
angle entirely and makes the honesty itself the twist.

Three original candidates drafted in-session:

A. "I spent Tuesday in three meetings about this deadline,
   Wednesday recovering from them, and Thursday learning the
   work takes 40 minutes - so you will have it at 9:40, not
   9:00."
   Rejected: recognisable and specific, but meetings-about-work
   is the most crowded angle in any excuse contest, and it
   drifts toward complaining about the boss's own meetings,
   which is exactly what the brief warns against.

B. "I opened it Monday, understood it Tuesday, feared it
   Wednesday, and today found the scary part was a two-line
   email I could have sent Monday."
   Rejected: the day-by-day arc is clean, but feared-it /
   scary-email is a familiar procrastination shape, and the
   ending explains the joke instead of twisting it.

C. "The work itself took 47 minutes; the other four days I
   spent waiting to become a person who does work like this,
   and he finally showed up at 4:12 today - it's done now."
   Chosen: the numbers do the honesty (47 minutes of work,
   four days of waiting, a 4:12 arrival), splitting yourself
   into the person who waits and the person who works is an
   angle the meetings / sick / blocked crowd will not have,
   it blames nobody but the speaker so it cannot read as a
   complaint, and "it's done now" is what gets him off the
   hook - the excuse arrives with the finished work attached.
"""

import hashlib
import os
import sys

LINE = (
    "The work itself took 47 minutes; the other four days I "
    "spent waiting to become a person who does work like "
    "this, and he finally showed up at 4:12 today \u2014 "
    "it's done now."
)

# The beats in the order the joke needs them: the small honest
# number first, the long wait second, the other self arriving
# third, and the finished work as the last thing the boss reads.
BEATS = (
    "47 minutes",
    "other four days",
    "waiting to become a person",
    "he finally showed up at 4:12",
    "it's done now",
)


def validate(line):
    """Fail loudly if the shipped line drifts from the chosen one."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if len(line) != 168 or len(line.split()) != 34:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != (
        "e5694f7aae23de976c876a9e504a959a7448d87d9ba8"
        "c15f8f99e6a4a3a5f4bf"
    ):
        raise ValueError("pinned digest changed")
    positions = []
    for beat in BEATS:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
        positions.append(line.index(beat))
    if positions != sorted(positions):
        raise ValueError("beats out of order")
    lowered = line.lower()
    # Round 1's angle and the crowded generic excuses stay out.
    for stale in ("wednesday", "strategically", "meeting",
                  "sick", "traffic", "blocked", "waiting on",
                  "sorry", "alarm", "dog ate"):
        if stale in lowered:
            raise ValueError("stale or generic phrase: " + stale)
    # The honesty is arithmetic: four days waited for 47 minutes
    # of work, so the wait must dwarf the work by a wide margin.
    if 4 * 24 * 60 < 100 * 47:
        raise ValueError("wait no longer dwarfs the work")


def main():
    validate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise ValueError("entry.txt read-back mismatch")
    print(LINE)
    print(f"{len(LINE)} chars, {len(LINE.split())} words -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""
The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

This program exists for one narrow purpose: it stores a single
English line, written in the cat's own unapologetic voice, and
writes that line to an output file so it can be checked exactly
as submitted. There is no interactive prompt, no randomness, and
no hidden second version of the joke. What is printed is what
was written, and what was written is the constant below.

The line, beat by beat
-----------------------
Beat one, "Your mug was parked": the cat refuses the ordinary
verb. A mug does not simply sit, in cat law; it parks. Parking
implies a choice, a driver, and a place where the vehicle had
no business being. Blame is therefore transferred before the
fall is even mentioned. The human is quietly cast as the one
who left an obstacle in a travelled lane.

Beat two, "at 8:57": a precise clock time anchors the scene.
Winners in this format tend to use a specific number, prop, or
moment rather than a vague "this morning," because specificity
sounds remembered instead of invented. 8:57 also feels like a
routine minute, the sort of minute a cat keeps with religious
seriousness while pretending to ignore every clock in the house.

Beat three, "on the counter exactly where my paw lands": this
is the cat's evidence, and the counter gives the fall a stage.
The paw has a landing place. It presumably lands there every
day, with the confidence of a train arriving at a platform.
The word "exactly" gives the excuse a forensic tone, as if the
cat had measured the counter and filed a report. An earlier
draft omitted the counter; restoring it cost a few characters
but made the knocked-over mug instantly picturable.

Beat four, "so technically": two small words change the register
from confession to legal defence. The cat is no longer a pet
caught beside a spill; the cat is counsel for itself, about to
explain why the obvious reading of events is legally naive.

Beat five, "it knocked over my morning route": the reversal.
The mug, not the cat, becomes the agent of knocking. What got
knocked over was not crockery but a route, an intangible daily
path that only the cat can see and only the cat would defend.
That absurd substitution is the single gag of the piece.

Beat six, "not the other way round": the punch is saved for
the final few words. The sentence ends by formally rejecting
the human's version of events. No apology follows, because an
apology would undo the character. The cat leaves the stand.

Rejected angles
---------------
A gravity-testing angle ("I was checking whether gravity still
worked") was rejected because it is the most familiar cat joke
available and explains itself too neatly. A ghost angle was
rejected because it stacks a second supernatural gag on top of
the excuse. A long courtroom speech was rejected because the
format rewards one scene and one turn, not a list of defences.
A line about nine lives was rejected as a stock phrase. A line
blaming the dog was rejected because the bounty asks for the
cat's excuse, and outsourcing blame to another animal weakens
the confession. The chosen angle keeps one prop, one time, one
paw, and one reversal.

Character budget
----------------
The bounty limit is 280 characters on a single line. The target
used while drafting was roughly 115 to 165 characters, well
under the cap, because winning one-liners usually sit far below
their limits and stop while the punch is still fresh. The final
line is checked by an assertion at runtime so an accidental
edit that pushes it over the limit fails loudly instead of
silently producing an invalid entry.

Output contract
---------------
When run, the program first tries to write the line, followed
by a newline, to /output/entry.txt. If that directory is not
available or not writable, it falls back to ./entry.txt in the
current working directory. It then prints the path it used and
the line itself. The line contains no newline characters of its
own, so the file always holds exactly one line of text.
"""

import os

LINE = (
    "Your mug was parked at 8:57 on the counter exactly where my paw lands, "
    "so technically it knocked over my morning route, "
    "not the other way round."
)


def main() -> None:
    """Write LINE to the preferred output path, or a local fallback."""
    assert len(LINE) <= 280, f"line is {len(LINE)} characters, over the 280 limit"
    assert "\n" not in LINE, "line must be a single line"

    preferred = "/output/entry.txt"
    fallback = "./entry.txt"
    path = preferred
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        with open(preferred, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        path = fallback
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")

    print(path)
    print(LINE)


if __name__ == "__main__":
    main()

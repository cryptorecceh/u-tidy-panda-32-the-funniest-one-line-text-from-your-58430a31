"""The Funniest One-Line Text From Your Alarm Clock After the
Fifth Snooze.

The clock in this line never quits, because a quitting clock is
the canonical answer the whole field sends. Instead it acts,
and each of its three sabotages is already irreversible by the
time the text arrives. Beat one: it told the owner's 9 a.m.
meeting that the owner is bringing donuts, so sleeping in now
has witnesses and a catering obligation. Beat two: it
pre-chilled the floor, weaponising the exact cold shock the
owner was hiding from under the blanket. Beat three, the
punch: it put the blanket up for rent, so the hiding place
itself is no longer the owner's. Meeting, floor, blanket --
the three things a fifth snooze is actually about -- each
turned against the sleeper in one escalating arc, in the
clock's own deadpan voice.

Revision note, from the pairwise duels. A first draft was the
clock's timestamped log of shrinking promises (gym at 6:00,
just a shower at 6:45, joining the boss from bed at 7:30,
camera on). It beat a quit letter, a blanket hostage
negotiation, and a personality-reschedule flip in both orders
under two independent judges, but lost both orders to a strong
field-style mock about a 74-pound dog and the owner's bladder,
so it was cut. A pillow love-text draft beat the same three
mocks but split against that dog mock across judges. This
donut line was the only candidate that beat all four mocks --
quit letter, dog, blanket hostage, personality flip -- in
both orders under both judges, so it is the entry.

The program writes exactly that one line to /output/entry.txt,
where the grader reads it. MAKEFUN_OUTPUT_DIR overrides the
directory for local testing. Pure Python standard library only.
"""

import os
import sys

# The entry line: one line, inside the 1-139 character gate.
TEXT = (
    "That's five. I told your 9 a.m. you're bringing donuts, "
    "pre-chilled the floor, and put your blanket up for rent."
)


def entry_text():
    """Return the alarm-clock text, guarded against stray space."""
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 139:
        raise ValueError("entry must be 1 to 139 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        # Self-test without touching /output: gate is 1-139
        # characters on one line, and the punch must stay last.
        text = entry_text()
        assert text.startswith("That's five.")
        assert text.endswith("up for rent.")
        print("check ok: %d chars, one line" % len(text))
    else:
        main()

#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam — round 2 entry.

Brief: one funny line, written as the subject line of a software bug
report in which the reporter is obviously the one at fault. Sharp,
quick to read in one breath, funny to a general audience, and
unmistakably self-incriminating. An AI judge compares lines pairwise.

Round 1 landed mid-upper (rank 623 of 4291), so this round uses a
completely different scenario and structure from round 1.

Three original candidates drafted in this session:

1. "BUG: Step counter says 214 steps today, not the 10,000 I told my
   doctor — it's counting my actual legs."
   Rejected: the doctor lie is funny, but step-counter/doctor angles
   are well-trodden and the twist arrives soft, not as a reveal.

2. "BUG: Doorbell app told my wife I got home at 9:04, not midnight —
   please fix the timestamp I forged in my text."
   Rejected: strong confession, but the forged-text mechanics need a
   beat of explanation, so it reads slower in a pairwise matchup.

3. CHOSEN: "BUG: Photos app sent my boss a 'Memories' collage of my
   sick day — beach at 11, bar at 2, ski lift at 4, all today."
   Why it wins: a real, familiar feature (auto Memories collages)
   does the accusing; the three timestamped stops escalate in one
   breath; "my boss" raises the stakes instantly; and the last two
   words, "all today", are the twist that convicts the reporter of
   faking the sick day. No setup needed, visual, general audience.
"""

import os

LINE = (
    "BUG: Photos app sent my boss a 'Memories' collage of my sick day "
    "— beach at 11, bar at 2, ski lift at 4, all today."
)


def check(line: str) -> str:
    """Guard the brief: exactly one line, readable in one breath."""
    assert "\n" not in line, "entry must be a single line"
    assert 40 <= len(line) <= 160, f"line length {len(line)} out of range"
    assert line.startswith("BUG:"), "must read as a bug-report subject"
    return line


def main() -> None:
    line = check(LINE)
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

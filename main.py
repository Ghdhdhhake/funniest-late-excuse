#!/usr/bin/env python3
"""Entry for make.fun's "Funniest Late Excuse: One Sentence, Judged".

The contest asks for a single sentence, the funniest excuse for
walking into a meeting late, capped at 199 characters. A judge model
compares the lines two at a time on how absurd the excuse is, how
cleanly the joke lands in one line, how fresh it feels and how well
it is worded.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (single sentence, 1-199
characters) before anything is written, so a bad edit fails loudly
here instead of at judging time.
"""

import os

# The excuse: the snooze button unionised and HR had to approve
# the overtime paperwork before the morning could start.
# 117 characters, one sentence.
ENTRY = (
    "My alarm went off, my snooze button filed for overtime, and by "
    "the time HR approved the paperwork I was already late."
)


def main() -> None:
    # Gate: the contest counts characters and sentences exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be a single sentence"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
